# Day 15 | Document loaders with Llama 3.2

Open [the handout](handout.pdf) and use the numbered notebooks in order. We saved the outputs so you can read them before running the examples. The [news report](notebooks/data/report.md) includes the source headlines. The [speaker notes](notebooks/data/ppt_script.md) follow the sample deck.

## Before you run the cells

Choose the course Python 3.12 environment. Start Ollama with llama3.2 installed. Open each notebook from its notebooks folder. Restart the kernel if you already imported scripts.llm so Python reads the revised file.

The course requirements cover LangChain and Docling. If the extra readers are missing, run this once in a notebook cell. The first line adds the token counter and the Office readers. The second adds the file types for MarkItDown. The last line selects the text reader for scans that works with our Docling version.

~~~python
%pip install tiktoken "unstructured[pptx,xlsx]==0.16.25" nltk docx2txt
%pip install "markitdown[pdf,docx,pptx,xlsx,youtube-transcription]==0.1.8"
%pip install rapidocr==3.9.1 onnxruntime
~~~

Restart the kernel after installation. The five news pages need internet. The first run also downloads some reading tools. The language model runs on this computer. The optional video example stays off.

## Notebooks

1. [PDF Document Loaders](notebooks/1-PDF%20Document%20Loaders.ipynb)
2. [Webpage Loaders](notebooks/2-Webpage%20Loaders.ipynb)
3. [Microsoft Office Files PPT Excel and Word Reader](notebooks/3-Microsoft%20Office%20Files%20PPT%20Excel%20and%20Word%20Reader.ipynb)
4. [MarkitDown-Microsoft](notebooks/4-MarkitDown-Microsoft.ipynb)
5. [Docling-IBM](notebooks/5-Docling-IBM.ipynb)

Keep data and scripts beside the notebooks. The PDF files are in rag-dataset. The save cells replace the generated files when you rerun them. News stories change, so your report may differ from the saved example.

We adapted the [source notebooks](https://github.com/laxmimerit/Langchain-and-Ollama/tree/main/08.%20Document%20Loaders) and used the [RAG dataset](https://github.com/laxmimerit/rag-dataset).
