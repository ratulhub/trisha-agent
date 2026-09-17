# tests/test_browser_research.py
import unittest
from unittest.mock import patch, MagicMock

from actions.browser_control import (
    _clean_html_to_sections,
    extract_info_page,
    research_site_crawl,
    browser_control,
)


SAMPLE_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Daffodil International University - Admission & Tuition</title>
</head>
<body>
    <header><nav><a href="/home">Home</a><a href="/about">About</a></nav></header>
    <main>
        <h1>Department of Computer Science and Engineering (CSE)</h1>
        <p>Welcome to DIU CSE. Our curriculum prepares future leaders in technology and software engineering.</p>
        
        <h2>Admission Requirements</h2>
        <p>Candidates must have minimum GPA 2.50 in both SSC and HSC examinations with Physics and Mathematics.</p>
        
        <h2>Tuition Fees & Waiver</h2>
        <p>Total cost for B.Sc. in CSE (148 credits) is approximately 8,50,000 BDT. Up to 100% scholarship is offered based on SSC/HSC results.</p>
        
