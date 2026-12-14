# Day 14: Document Loaders

Use the notebook and handout linked from the course lesson index. The student notebook is notebooks/practice.ipynb and its handout is handout.pdf.

Run the notebook from its notebooks folder with KGP Talkie (course). It uses the existing root .env and shared root requirements. Keep GROQ_API_KEY in that root .env. The assets folder contains the CampusX sample files.

Sequence: TextLoader, PyPDFLoader, DirectoryLoader, load versus lazy_load, WebBaseLoader, CSVLoader. The added Groq chain asks two supported questions and one missing-detail question for each source. Real outputs are saved in the notebook.

The source examples and sample files come from https://github.com/campusx-official/langchain-document-loaders/ . The web example uses the tested Books to Scrape demo page instead of the source's Flipkart page.

Loading a document is the first step towards RAG. These Q&A examples use selected source text directly, without vector search.
