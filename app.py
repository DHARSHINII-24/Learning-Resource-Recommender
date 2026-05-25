import streamlit as st
from recommender import recommend

st.set_page_config(page_title="Learning Resource Recommender")

st.title("📚 Learning Resource Recommender")

st.write("Get personalized learning resources for your weak topics.")

topic = st.text_input("Enter weak topic")

if st.button("Recommend"):

    if topic.strip() == "":
        st.warning("Please enter a topic")
    else:
        results = recommend(topic)

    if results:

        st.subheader("Recommended Resources")

        for item in results:

            st.success(item["Title"])

            st.write("📌 Topic:", item["Topic"])
            st.write("📖 Type:", item["Type"])
            st.write("⭐ Rating:", item["Rating"])

            st.write("---")

    else:
        st.error("No recommendations found")