
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="AI Impact on Students", layout="wide")

@st.cache_data
def load_data():
    return pd.read_csv("ai_student_impact_dataset (1).csv")

df = load_data()

st.sidebar.title("Impact of Ai on Students Analysis")
st.sidebar.subheader("Created By : Shreya Aggarwal")
st.sidebar.subheader("Roll Number : 12400229")
st.sidebar.divider()

page = st.sidebar.radio(
    "Go to",
    ["Project Overview", "Dataset Overview", "Data Preprocessing", "Visualizations"]
)

st.title("🤖 AI Impact on Students Dashboard")

if page == "Project Overview":
    st.header("Project Introduction")
    st.write("""
    This project analyzes the impact of Generative AI on students, focusing on academic
    performance, AI dependency, burnout, prompt engineering skills, and learning outcomes.
    """)

    st.subheader("Objectives")
    st.markdown("""
    - Study the adoption of AI among students.
    - Analyze GPA changes before and after AI usage.
    - Evaluate AI dependency and burnout levels.
    - Explore prompt engineering and skill retention.
    - Generate actionable insights using data visualization.
    """)

    st.subheader("Tools & Technologies")
    st.markdown("""
    - Python
    - NumPy
    - Pandas
    - Matplotlib
    - Seaborn
    - Plotly
    - Streamlit
    - Jupyter Notebook
    """)

elif page == "Dataset Overview":
    st.header("Dataset Overview")
    st.write(f"Rows: {df.shape[0]}")
    st.write(f"Columns: {df.shape[1]}")

    st.subheader("Dataset Information")
    info_df = pd.DataFrame({
        "Column": df.columns,
        "Data Type": [str(x) for x in df.dtypes],
        "Unique Values": [df[c].nunique() for c in df.columns]
    })
    st.dataframe(info_df, use_container_width=True)

    #st.subheader("Columns Present")
    # st.write(['Student_ID', 'Major_Category', 'Year_of_Study', 'Pre_Semester_GPA', 'Weekly_GenAI_Hours', 'Primary_Use_Case', 'Prompt_Engineering_Skill', 'Tool_Diversity', 'Paid_Subscription', 'Traditional_Study_Hours', 'Perceived_AI_Dependency', 'Institutional_Policy', 'Anxiety_Level_During_Exams', 'Post_Semester_GPA', 'Skill_Retention_Score', 'Burnout_Risk_Level'])

elif page == "Data Preprocessing":
    st.header("Data Preprocessing")

    st.subheader("Missing Values")
    missing = df.isnull().sum().reset_index()
    missing.columns = ["Column", "Missing Count"]
    st.dataframe(missing, use_container_width=True)

    st.subheader("Duplicate Values")
    st.write(f"Total Duplicate Rows: {df.duplicated().sum()}")

    st.subheader("Outlier Detection (IQR Method)")
    numeric_cols = df.select_dtypes(include="number").columns
    outlier_report = []
    for col in numeric_cols:
        q1 = df[col].quantile(0.25)
        q3 = df[col].quantile(0.75)
        iqr = q3 - q1
        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr
        count = ((df[col] < lower) | (df[col] > upper)).sum()
        outlier_report.append([col, count])

    outlier_df = pd.DataFrame(outlier_report,
                              columns=["Column", "Outlier Count"])
    st.dataframe(outlier_df, use_container_width=True)

    st.subheader("Preprocessing Report")
    st.markdown("""
    - Missing values were detected and reviewed.
    - Duplicate records were identified.
    - Outliers were detected using the IQR method.
    - No outlier treatment was performed.
    - Dataset is ready for exploratory analysis and visualization.
    """)

else:
    st.header("Visualizations")
    st.write("Add all charts from the Jupyter notebook in this section.")

    if "Weekly_GenAI_Hours" in df.columns:
        fig = px.histogram(df, x="Weekly_GenAI_Hours")
        st.plotly_chart(fig, use_container_width=True)
        st.write("""- Most students spend a moderate amount of time (0–10 hours) using Generative AI each week, while only a few students use AI extensively for more than 20–30 hours. """)
        st.divider()

    if "Primary_Use_Case" in df.columns:
        fig = px.pie(df, names="Primary_Use_Case")
        st.plotly_chart(fig, use_container_width=True)
        st.write("""
        -  Debugging and Troubleshooting is the most common use case (24.6%), indicating that students frequently rely on AI to solve coding and technical problems.
        -  Copywriting and Drafting account for a significant share (24%), suggesting that AI is widely used for assignments, reports, and content creation.
        -  Ideation is another major use case (21.4%), showing that students use AI to generate ideas and enhance creativity.
        -  Summarizing and Reading assistance (17.3%) demonstrates that AI helps students understand and condense study materials.
        -  Direct Answer Generation has the lowest percentage (12.7%), implying that students are not solely dependent on AI for obtaining answers and may be using it more as a support tool. """)
        st.divider()


    if "Pre_Semester_GPA" in df.columns and "Post_Semester_GPA" in df.columns:
        temp = df.copy()
        temp["GPA_Change"] = temp["Post_Semester_GPA"] - temp["Pre_Semester_GPA"]
        fig = px.scatter(temp, x="Weekly_GenAI_Hours", y="GPA_Change")
        st.plotly_chart(fig, use_container_width=True)
        st.write("""- The scatter plot suggests that AI usage has a mixed impact on academic performance. While many students experience slight improvements in GPA with moderate AI usage, there is no strong evidence that increased AI usage directly leads to better grades. This indicates that AI should be viewed as a supplementary learning tool rather than a guaranteed predictor of academic success.""")
        st.divider()

    if "Burnout_Risk_Level" in df.columns:
        burnout = (df['Burnout_Risk_Level'].value_counts().reset_index())
        fig = px.bar(burnout,x='Burnout_Risk_Level',y='count',color='Burnout_Risk_Level',color_discrete_sequence=px.colors.qualitative.Pastel,title='Distribution of Burnout Risk Levels')
        st.plotly_chart(fig, use_container_width=True)
        st.write("""
        - Most students fall under the Medium burnout risk category, indicating that a significant proportion of students experience moderate levels of stress while using AI tools.
        - The Low burnout risk group is the second largest, suggesting that many students are able to manage AI usage effectively without experiencing excessive stress.
        - A considerable number of students are classified as High burnout risk, highlighting the need for increased awareness regarding mental health and responsible AI usage.
        - The distribution suggests that burnout is a widespread concern among students and should be monitored by educational institutions.
        - The presence of all three categories (Low, Medium, and High) demonstrates that students are affected differently by AI adoption, emphasizing the importance of personalized support systems.""" )
        st.divider()

    if "Paid_Subscription" in df.columns:
        fig = px.pie(df,names='Paid_Subscription',title='Paid Subscription Distribution',color_discrete_sequence=px.colors.qualitative.Pastel)
        st.plotly_chart(fig, use_container_width=True)
        st.write("""- The majority of students (57.7%) prefer free AI tools, indicating that cost and accessibility play a significant role in AI adoption among students. However, a considerable proportion (42.3%) are willing to invest in premium AI services, reflecting the growing importance of AI in education.""")
        st.divider()

    if "Burnout_Risk_Level" in df.columns and "Weekly_GenAI_Hours" in df.columns:
        fig = px.violin(df,x='Burnout_Risk_Level',y='Weekly_GenAI_Hours',color='Burnout_Risk_Level',color_discrete_sequence=px.colors.qualitative.Pastel2,title='Burnout Risk Across AI Usage Levels')
        st.plotly_chart(fig, use_container_width=True)
        st.write("""- The violin plot suggests that students with higher weekly GenAI usage are more likely to experience moderate to high burnout risk. However, burnout appears to be influenced by several factors in addition to AI usage.""")
        st.divider()

    if "Perceived_AI_Dependency" in df.columns and "Anxiety_Level_During_Exams" in df.columns:
        fig = px.scatter(df,x='Perceived_AI_Dependency',y='Anxiety_Level_During_Exams',color='Burnout_Risk_Level',color_discrete_sequence=px.colors.qualitative.Pastel,title='AI Dependency vs Anxiety')
        st.plotly_chart(fig, use_container_width=True)
        st.write("""- The scatter plot indicates that increased dependence on AI tools is associated with higher anxiety levels during examinations, particularly among students with a high burnout risk.""")
        st.divider()

    if "Year_of_Study" in df.columns:
        fig = px.histogram(data_frame=df,x="Year_of_Study",color="Major_Category",barmode="group",title="Major & Year-wise Trends",color_discrete_sequence=px.colors.qualitative.Pastel)
        fig.update_layout(xaxis_title="Year of Study",yaxis_title="Number of Students",template="plotly_white",title_x=0.5)
        st.plotly_chart(fig, use_container_width=True)
        st.write("""
        - STEM students dominate AI usage across all years of study, indicating that students from technical backgrounds are the primary adopters of AI tools.
        - Business and Humanities students also show significant engagement with AI, suggesting that AI adoption is expanding beyond traditionally technical disciplines.
        - Graduate students have comparatively lower representation across all majors, which may indicate a smaller sample size or different patterns of AI usage among postgraduate students.
        - Freshman and Junior students exhibit high participation levels, demonstrating that AI tools are being adopted early in students' academic journeys.
        - AI usage is widespread across diverse academic fields, highlighting the growing importance of AI literacy irrespective of a student's major.""")
        st.divider()                
                          
    st.info("Continue adding the remaining visualizations from the notebook in this section.")
