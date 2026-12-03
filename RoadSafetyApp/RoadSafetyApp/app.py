

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from preprocessing import merge_data,NAMES
from prediction import predict
from database import QUERIES
import mysql.connector
from login import login, logout
st.set_page_config(page_title='Smart City Road Safety',page_icon='🚦',layout='wide')
# Login and Logout
if not login():
    st.stop()

logout()
st.markdown('''<style>[data-testid="stSidebar"]{background:#1D2940;} [data-testid="stSidebar"] *{color:#fff;} [data-testid="stMetric"]{background:white;padding:16px;border-radius:12px;border:1px solid #e5e7eb;} </style>''',unsafe_allow_html=True)
st.title('Smart City Traffic and Road Safety Analytics System')
st.caption('Karnataka • 2023–2026 • Synthetic research data, not official accident statistics')
@st.cache_data
def load(): return merge_data()
if 'data' not in st.session_state: st.session_state.data=load()
full=st.session_state.data.copy()
page=st.sidebar.radio('ROAD SAFETY | Navigation',['Home','Data Processing','Road Accidents','Emergency Response','Pedestrian Safety','Public Transport','EDA Analysis','Prediction','SQL Analysis','Reports','About'])
if page=='Data Processing':
    st.header('Merge and validate four datasets')
    files=[st.file_uploader(n,type='csv',key=n) for n in NAMES]
    if st.button('Merge uploaded files'):
        try:
            if not all(files): raise ValueError('Upload all four CSV files')
            st.session_state.data=merge_data(files); st.success('Merge validated'); st.rerun()
        except Exception as e: st.error(str(e))
    if st.button('Restore original datasets'): st.session_state.data=load(); st.rerun()
    st.write({'Rows':len(full),'Columns':len(full.columns),'Missing values':int(full.isna().sum().sum()),'Duplicates':int(full.duplicated().sum())})
    st.dataframe(full.head(100)); st.download_button('Download merged CSV',full.to_csv(index=False),'combined_road_safety.csv')
    st.stop()
full['Year']=full.Date.dt.year
full['Month']=full.Date.dt.month
full['Day']=full.Date.dt.day_name()
hour=pd.to_datetime(full.Time,format='mixed',errors='coerce').dt.hour
full['Time Slot']=pd.cut(hour,[-1,5,11,17,23],labels=['Night','Morning','Afternoon','Evening'])
d=full.copy()
for col in ['Year','City','Location','Vehicle_Type','Weather_Condition','Accident_Severity']:
    vals=st.sidebar.multiselect(col,sorted(full[col].dropna().unique()),key=col)
    if vals: d=d[d[col].isin(vals)]
if d.empty: st.warning('No matching records. Change filters.'); st.stop()
px.defaults.color_discrete_sequence=['#7955E9','#38A5D8','#E9A0CB','#F59E0B','#64748B']
def chart(fig): st.plotly_chart(fig,use_container_width=True)
def count(col,frame=d): return frame.groupby(col,observed=True).size().reset_index(name='Accidents')
def bar(col,frame=d): return px.bar(count(col,frame),x=col,y='Accidents',title=col.replace('_',' '))
def metrics():
    for c,(label,v) in zip(st.columns(5),[('Total accidents',f'{d.Accident_ID.nunique():,}'),('Injuries',f'{d.Injuries.sum():,}'),('Fatalities',f'{d.Fatalities.sum():,}'),('Public transport',f'{d.Public_Transport_Involved.eq("Yes").sum():,}'),('Avg response (min)',f'{d.Total_Response_Minutes.mean():.2f}')]): c.metric(label,v)
if page=='Home':
    metrics(); a,b,c=st.columns(3)
    with a: chart(px.pie(count('Accident_Severity'),names='Accident_Severity',values='Accidents',hole=.55,title='Accident severity'))
    with b: chart(px.line(d.groupby(['Year','Month']).size().reset_index(name='Accidents'),x='Month',y='Accidents',color='Year',title='Monthly trend'))
    with c: chart(px.bar(count('City').nlargest(5,'Accidents'),x='Accidents',y='City',orientation='h',title='Top 5 cities'))
    a,b,c=st.columns(3)
    with a:
        m=pd.crosstab(d.Day,d['Time Slot']).reindex(['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'],fill_value=0); chart(px.imshow(m,text_auto=True,title='Day and time',color_continuous_scale='Purples'))
    with b: chart(px.bar(d.groupby(['Weather_Condition','Accident_Severity']).size().reset_index(name='Accidents'),x='Weather_Condition',y='Accidents',color='Accident_Severity',title='Weather and severity'))
    with c:
        g=d.groupby('City')[['Injuries','Fatalities']].sum(); f=make_subplots(specs=[[{'secondary_y':True}]]); f.add_bar(x=g.index,y=g.Injuries,name='Injuries'); f.add_scatter(x=g.index,y=g.Fatalities,name='Fatalities',secondary_y=True); f.update_layout(title='City injuries and fatalities'); chart(f)
    st.info(f'Most frequent accident cause in selected records: {d.Accident_Cause.mode().iloc[0]}')
elif page=='Road Accidents':
    metrics(); chart(bar('Accident_Cause')); chart(bar('Vehicle_Type')); chart(bar('Accident_Severity'))
elif page=='Emergency Response':
    st.metric('Average response minutes',round(d.Total_Response_Minutes.mean(),2)); chart(px.histogram(d,x='Total_Response_Minutes',nbins=20)); chart(px.box(d,x='Treatment_Outcome',y='Total_Response_Minutes')); chart(px.line(d.groupby('Hospital_Distance_km',as_index=False).Total_Response_Minutes.mean(),x='Hospital_Distance_km',y='Total_Response_Minutes'))
elif page == 'Pedestrian Safety':

    p = d[d.Pedestrian_Involved.eq('Yes')]

    st.subheader("Pedestrian Safety Analysis")

    st.metric(
        'Pedestrian Injuries',
        f"{int(p.Pedestrian_Injury_Count.sum()):,}"
    )

    # Treemap Chart
    chart(px.treemap(
        count('Pedestrian_Safety_Risk', p),
        path=['Pedestrian_Safety_Risk'],
        values='Accidents',
        color='Pedestrian_Safety_Risk',
        color_discrete_map={
            'High': '#5425A8',
            'Medium': '#9575CD',
            'Low': '#D4C5F9'
        },
        title='Pedestrian Safety Risk Analysis'
    ))

    # Bar Chart
    chart(px.bar(
        p.groupby('Crossing_Type', as_index=False)
        .Pedestrian_Injury_Count.sum(),
        x='Crossing_Type',
        y='Pedestrian_Injury_Count',
        color_discrete_sequence=['#7955E9'],
        title='Pedestrian Injuries by Crossing Type'
    ))
elif page=='Public Transport':
    p=d[d.Public_Transport_Involved.eq('Yes')]; st.metric('Incidents',len(p)); chart(px.bar(p.groupby(['Transit_Mode','Transit_Safety_Risk']).size().reset_index(name='Incidents'),x='Transit_Mode',y='Incidents',color='Transit_Safety_Risk')); chart(px.box(p,x='Transit_Mode',y='Passenger_Count_Estimate'))
elif page=='EDA Analysis':
    import seaborn as sns
    import matplotlib.pyplot as plt
    t=st.radio('Analysis',['Univariate','Bivariate','Multivariate'],horizontal=True)
    if t=='Univariate':
        chart(bar('City')); chart(px.pie(count('Accident_Severity'),names='Accident_Severity',values='Accidents')); chart(px.histogram(d,x='Total_Response_Minutes',nbins=20)); chart(bar('Pedestrian_Safety_Risk'))
    elif t=='Bivariate':
        chart(px.bar(d.groupby(['Weather_Condition','Accident_Severity']).size().reset_index(name='Accidents'),x='Weather_Condition',y='Accidents',color='Accident_Severity',barmode='group')); chart(px.line(d.groupby('Hospital_Distance_km',as_index=False).Total_Response_Minutes.mean(),x='Hospital_Distance_km',y='Total_Response_Minutes')); chart(px.scatter(d,x='Pedestrian_Count_Estimate',y='Pedestrian_Injury_Count')); chart(px.box(d,x='Transit_Mode',y='Passenger_Count_Estimate'))
    else:
        g=sns.pairplot(d[['Injuries','Ambulance_Travel_Minutes','Hospital_Distance_km','Total_Response_Minutes']].sample(min(1000,len(d)),random_state=42),diag_kind='hist'); st.pyplot(g.fig); plt.close(g.fig)
        cols=['Injuries','Fatalities','Hospital_Distance_km','Total_Response_Minutes','Pedestrian_Injury_Count','Passenger_Count_Estimate']; chart(px.imshow(d[cols].corr(),text_auto='.2f',zmin=-1,zmax=1,color_continuous_scale='RdBu_r'))
    st.dataframe(d.describe(include='all'))
elif page=='Prediction':
    st.caption('Original linear regression • 80/20 split • synthetic data only')
    if len(d)<10: st.warning('Select at least 10 records.')
    else:
        r,rm,p=predict(d); st.metric('R²',round(r,4)); st.metric('RMSE (minutes)',round(rm,2)); f=px.scatter(p,x='Actual',y='Predicted'); lo=p.Actual.min(); hi=p.Actual.max(); f.add_scatter(x=[lo,hi],y=[lo,hi],mode='lines',name='Perfect prediction'); chart(f)
elif page == 'SQL Analysis':

    st.header("SQL Analysis")

    questions = [
        "1. Overall KPI Analysis",
        "2. City-wise Accident Analysis",
        "3. Top 10 Accident Hotspots",
        "4. Top 5 Accident Causes",
        "5. Year-wise Accident Trends",
        "6. Weather and Accident Severity",
        "7. City-wise Emergency Response",
        "8. Response Time by Treatment Outcome",
        "9. Pedestrian Safety Analysis",
        "10. Public Transport Safety Risk Analysis"
    ]

    st.sidebar.subheader("SQL Questions")

    selected = st.sidebar.radio(
        "Select SQL Question",
        questions
    )

    q = questions.index(selected)

    st.subheader(selected)

    st.caption(
        "SQL queries use the MySQL safedata table."
    )

    host = st.text_input("Host", "localhost")
    user = st.text_input("User", "root")
    password = st.text_input("Password", type="password")
    db = st.text_input("Database", "roadsafedb")

    st.code(QUERIES[q], language="sql")

    if st.button("Run SQL Query"):

        try:

            with mysql.connector.connect(
                host=host,
                user=user,
                password=password,
                database=db,
                connection_timeout=5
            ) as conn:

                with conn.cursor() as cur:

                    cur.execute(QUERIES[q])

                    result = pd.DataFrame(
                        cur.fetchall(),
                        columns=cur.column_names
                    )

            st.success("Query executed successfully!")

            st.dataframe(result)

            st.download_button(
                "Download SQL Result",
                result.to_csv(index=False),
                file_name="sql_result.csv",
                mime="text/csv"
            )

        except Exception as e:

            st.error(f"Database connection/query failed: {e}")
elif page=='Reports':
    metrics(); search=st.text_input('Search city or location'); result=d[d.City.str.contains(search,case=False,regex=False)|d.Location.str.contains(search,case=False,regex=False)]; st.dataframe(result); st.download_button('Download filtered data',result.to_csv(index=False),'road_safety_report.csv'); summary=f'Synthetic road safety summary\nRecords: {len(result)}\nInjuries: {result.Injuries.sum()}\nFatalities: {result.Fatalities.sum()}\nAverage response minutes: {result.Total_Response_Minutes.mean():.2f}'; st.download_button('Download summary report',summary,'summary.txt')
else:
    st.write('Academic research project examining road accidents, emergency response, pedestrian safety and public transport safety. Four linked synthetic datasets. No live traffic measurements or official accident statistics. Regression is educational, not suitable for operational emergency decisions.')