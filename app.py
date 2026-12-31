import streamlit as st
from pypdf import PdfReader
from google import genai

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

st.title("Chat with PDF")
if "messages" not in st.session_state:
    st.session_state.messages = []
st.write("Upload a PDF and ask questions about it.")

uploaded_file = st.file_uploader("Upload your PDF", type="pdf")

if uploaded_file:
    reader = PdfReader(uploaded_file)
    pdf_text = ""
    for page in reader.pages:
        pdf_text += page.extract_text()

    st.success("PDF uploaded successfully!")

    question = st.text_input("Enter your question:")

    if st.button("Ask"):
        if question == "":
            st.warning("Please enter a question first.")
        else:
            with st.spinner("Thinking..."):
                prompt = f"""
                Answer the question using only the PDF text below:
                If the answer is not in the PDF, say exactly: "This information is not in the PDF."
                Do not guess. Do not use outside knowledge.
                Give exact numbers and names as they appear in the PDF.
                {pdf_text}

                Question: {question}
                """

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

        st.session_state.messages.append(
                {"question": question, "answer": response.text}
            )



    for message in st.session_state.messages:
        st.write("### Question:")
        st.write(message["question"])
        st.write("### Answer:")
        st.write(message["answer"])
        st.write("---")
