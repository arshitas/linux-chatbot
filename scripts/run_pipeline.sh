#!/bin/bash

echo "Scraping data..."
python ingestion/scrape_die_net.py
python ingestion/scrape_kernel_docs.py

echo "Processing..."
python processing/clean_text.py

echo "Embedding..."
python embeddings/embed.py

echo "Done!"