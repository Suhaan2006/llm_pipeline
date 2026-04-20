from ingestion.file_loader import load_txt, load_pdf
from ingestion.url_loader import load_url
from preprocessing.cleaner import clean_text
from preprocessing.chunker import chunk_text
from llm.client import call_llm
from llm.parser import safe_parse
from utils.retry import robust_llm_call
from storage.writer import save_json, save_csv
from reporting.report_generator import generate_report

def run_pipeline(files, urls):
    results = []

    for file in files:
        try:
            text = load_pdf(file) if file.endswith(".pdf") else load_txt(file)
            text = clean_text(text)
            chunks = chunk_text(text)

            for chunk in chunks:
                output = robust_llm_call(call_llm, chunk)
                parsed = safe_parse(output)
                results.append(parsed)

        except Exception as e:
            print(f"Skipping file: {file} | {e}")

    for url in urls:
        try:
            text = clean_text(load_url(url))
            chunks = chunk_text(text)

            for chunk in chunks:
                output = robust_llm_call(call_llm, chunk)
                parsed = safe_parse(output)
                results.append(parsed)

        except Exception as e:
            print(f"Skipping URL: {url} | {e}")

    save_json(results, "outputs/results.json")
    save_csv(results, "outputs/results.csv")

    report = generate_report(results)
    with open("outputs/report.txt", "w") as f:
        f.write(report)

if __name__ == "__main__":
    files = ["sample.pdf", "data.txt"]
    urls = ["https://example.com"]

    run_pipeline(files, urls)