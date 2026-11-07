"""
Script to generate the Layman's Terms Guide for KnowAI as a beautiful PDF.
Designed for simple, conversational, and intuitive understanding.
"""

import os
import subprocess
import sys

HTML_CONTENT = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>KnowAI — The Friendly, Plain-English Guide to How Everything Works</title>
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=Fira+Code:wght@400;500&display=swap');

    @page {
        size: A4;
        margin: 18mm 16mm 18mm 16mm;
        @bottom-right {
            content: "Page " counter(page);
            font-size: 8.5pt;
            font-family: 'Plus Jakarta Sans', sans-serif;
            color: #94a3b8;
        }
    }

    * {
        box-sizing: border-box;
    }

    body {
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
        color: #1e293b;
        line-height: 1.6;
        font-size: 10pt;
        background: #ffffff;
        margin: 0;
        padding: 0;
    }

    /* Cover Page */
    .cover {
        page-break-after: always;
        height: 100vh;
        display: flex;
        flex-direction: column;
        justify-content: center;
        padding: 40px 25px;
        background: linear-gradient(135deg, #f8fafc 0%, #eef2ff 100%);
        border: 1px solid #e0e7ff;
        border-radius: 12px;
    }

    .cover-badge {
        display: inline-block;
        background: #4f46e5;
        color: #ffffff;
        font-weight: 700;
        font-size: 9pt;
        text-transform: uppercase;
        letter-spacing: 1.2px;
        padding: 6px 14px;
        border-radius: 20px;
        margin-bottom: 24px;
        width: fit-content;
    }

    .cover h1 {
        font-size: 32pt;
        font-weight: 800;
        color: #0f172a;
        margin: 0 0 16px 0;
        line-height: 1.2;
    }

    .cover h2 {
        font-size: 15pt;
        font-weight: 500;
        color: #475569;
        margin: 0 0 25px 0;
        line-height: 1.45;
    }

    .cover-desc {
        font-size: 11pt;
        color: #64748b;
        max-width: 600px;
        margin-bottom: 35px;
        line-height: 1.6;
    }

    .cover-meta {
        padding-top: 25px;
        border-top: 2px solid #cbd5e1;
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 15px;
        font-size: 9.5pt;
        color: #64748b;
    }

    .cover-meta strong {
        color: #1e293b;
    }

    /* Typography */
    h1, h2, h3, h4 {
        color: #0f172a;
        font-weight: 700;
        page-break-after: avoid;
    }

    h1 {
        font-size: 18pt;
        color: #312e81;
        border-bottom: 2px solid #e2e8f0;
        padding-bottom: 8px;
        margin-top: 30px;
        margin-bottom: 14px;
    }

    h2 {
        font-size: 13.5pt;
        color: #1e1b4b;
        margin-top: 22px;
        margin-bottom: 10px;
    }

    h3 {
        font-size: 11pt;
        color: #334155;
        margin-top: 16px;
        margin-bottom: 6px;
    }

    p {
        margin: 0 0 10px 0;
        text-align: justify;
    }

    ul, ol {
        margin: 0 0 12px 0;
        padding-left: 22px;
    }

    li {
        margin-bottom: 5px;
    }

    /* Concept & Analogy Cards */
    .analogy-card {
        background: #fdf4ff;
        border-left: 5px solid #d946ef;
        padding: 12px 16px;
        border-radius: 0 8px 8px 0;
        margin: 14px 0;
        page-break-inside: avoid;
    }

    .analogy-title {
        font-weight: 700;
        color: #86198f;
        font-size: 10pt;
        margin-bottom: 4px;
        display: flex;
        align-items: center;
        gap: 6px;
    }

    .story-card {
        background: #f0fdf4;
        border-left: 5px solid #22c55e;
        padding: 12px 16px;
        border-radius: 0 8px 8px 0;
        margin: 14px 0;
        page-break-inside: avoid;
    }

    .story-title {
        font-weight: 700;
        color: #166534;
        font-size: 10pt;
        margin-bottom: 4px;
    }

    .bug-card {
        background: #fff1f2;
        border-left: 5px solid #f43f5e;
        padding: 12px 16px;
        border-radius: 0 8px 8px 0;
        margin: 14px 0;
        page-break-inside: avoid;
    }

    .bug-title {
        font-weight: 700;
        color: #9f1239;
        font-size: 10pt;
        margin-bottom: 4px;
    }

    .simple-box {
        background: #f8fafc;
        border: 1px solid #e2e8f0;
        border-radius: 8px;
        padding: 12px 16px;
        margin: 12px 0;
        page-break-inside: avoid;
    }

    /* Diagram */
    .flow-diagram {
        background: #1e1b4b;
        color: #e0e7ff;
        font-family: 'Fira Code', monospace;
        font-size: 8pt;
        padding: 14px;
        border-radius: 8px;
        margin: 14px 0;
        line-height: 1.45;
        white-space: pre;
        page-break-inside: avoid;
    }

    code {
        font-family: 'Fira Code', monospace;
        background: #f1f5f9;
        color: #4f46e5;
        padding: 2px 5px;
        border-radius: 4px;
        font-size: 8.5pt;
    }

    table {
        width: 100%;
        border-collapse: collapse;
        margin: 14px 0;
        font-size: 9pt;
        page-break-inside: avoid;
    }

    th, td {
        border: 1px solid #cbd5e1;
        padding: 7px 10px;
        text-align: left;
    }

    th {
        background: #f1f5f9;
        color: #0f172a;
        font-weight: 600;
    }

    .page-break {
        page-break-before: always;
    }

    .highlight {
        background-color: #fef08a;
        padding: 1px 4px;
        border-radius: 2px;
    }
</style>
</head>
<body>

<!-- COVER PAGE -->
<div class="cover">
    <div class="cover-badge">Unofficial Plain-English Guide</div>
    <h1>KnowAI Explained in Simple Words</h1>
    <h2>The complete story of how this project works, what every piece does, and all the problems we fought and solved along the way.</h2>
    <div class="cover-desc">
        Written for humans, not robots. If you want to intuitively understand how your project works from top to bottom—so you can explain it to friends, family, or interviewers without memorizing complicated jargon—this guide is for you.
    </div>
    <div class="cover-meta">
        <div>
            <strong>Author:</strong> Kabeer Ahmed<br>
            <strong>Project:</strong> KnowAI (PDF Question & Answer Assistant)<br>
            <strong>Live Website:</strong> knowai-kabeerak100.streamlit.app
        </div>
        <div>
            <strong>Date:</strong> November 2026<br>
            <strong>Format:</strong> Everyday Language & Real-Life Analogies<br>
            <strong>Status:</strong> 100% Working & Deployed Live
        </div>
    </div>
</div>

<!-- SECTION 1: THE BIG PICTURE -->
<h1>1. The 30-Second Elevator Pitch</h1>

<p>
    Imagine you have a 100-page dense textbook or user manual. You don't have time to read all 100 pages, and you have an urgent question: <em>"How do I reset my account?"</em> or <em>"What does paragraph 4 on page 32 mean?"</em>
</p>
<p>
    Normally, you'd have to search with Ctrl+F (which only finds exact matching words), or copy-paste the whole document into ChatGPT (which might be too long, or worse, ChatGPT might just make up a fake answer).
</p>
<p>
    <strong>KnowAI is your personal super-smart reading assistant.</strong> You upload any PDF document, and within seconds:
</p>
<ol>
    <li>It reads and organizes the whole document.</li>
    <li>When you ask a question in everyday English, it instantly finds the <strong>exact 2 or 3 snippets</strong> in the PDF that contain the answer.</li>
    <li>It hands those snippets to an ultra-fast AI language model with one strict rule: <em>"Answer the user's question using ONLY these snippets. Do NOT make anything up!"</em></li>
    <li>It replies with a clean, friendly explanation, and shows you the exact snippets it used so you can verify it yourself.</li>
</ol>

<div class="analogy-card">
    <div class="analogy-title">💡 The Real-World Analogy: The Open-Book Exam</div>
    <p>
        Think of ChatGPT as a student trying to answer questions purely from <strong>memory</strong>. Sometimes their memory is great, but sometimes they misremember or invent facts.
    </p>
    <p>
        <strong>KnowAI is like giving that genius student an Open-Book Exam.</strong> Instead of guessing from memory, a lightning-fast assistant flips the book open to the exact page, points to the paragraph, and says: <em>"Read this paragraph, and summarize the answer for me."</em> That is what is called <strong>RAG</strong> (Retrieval-Augmented Generation).
    </div>
</div>

<!-- SECTION 2: HOW THE INVISIBLE ENGINE WORKS -->
<div class="page-break"></div>
<h1>2. How the Invisible Engine Works (Step-by-Step)</h1>

<p>
    When you click <strong>"Process PDF"</strong> on the website, here is what actually happens behind the scenes. Nothing is magic; it is just 5 simple steps working together:
</p>

<div class="flow-diagram">
+-----------------------------------------------------------------------------------+
|                        HOW KNOWAI WORKS IN 5 SIMPLE STEPS                         |
+-----------------------------------------------------------------------------------+

[STEP 1: READING]
PDF File ────────▶ pypdf extracts all the raw letters and words into plain text.

[STEP 2: CUTTING INTO INDEX CARDS]
Plain Text ──────▶ LangChain cuts the text into neat "Index Cards" (~200 words each).
                   They overlap slightly so no sentences get cut in half!

[STEP 3: TRANSLATING TO NUMBERS (EMBEDDINGS)]
Index Cards ─────▶ Sentence-Transformer translates the MEANING of each card
                   into a unique list of 384 numbers (like GPS coordinates for ideas).

[STEP 4: STORING IN A SPEEDY FILING CABINET]
Number Lists ────▶ FAISS organizes these numbers into a lightning-fast library.

[STEP 5: ANSWERING YOUR QUESTION]
Your Question ───▶ Translated into numbers ──▶ Finds the 3 closest cards 
                 ──▶ Sent to Groq AI (Qwen) ──▶ Gives you the final grounded answer!
</div>

<h3>Step 1: Reading the PDF (<code>pdf_utils.py</code>)</h3>
<p>
    PDF files are weird inside. They are not like Word documents; they are instructions on where to paint ink on a page! We use a Python tool called <code>pypdf</code> that goes page-by-page, strips away the fonts, colors, and layout, and pulls out all the pure text into one long string. If someone uploads a photo of a document (with no real text), our code detects it and politely tells them: <em>"This PDF has no readable text!"</em>
</p>

<h3>Step 2: Cutting into "Index Cards" (<code>chunking.py</code>)</h3>
<p>
    If you throw a 50-page text dump at an AI, it gets overwhelmed and confused. So we cut the document into smaller pieces called <strong>chunks</strong> (think of them as index cards of about 200–250 words each).
</p>
<div class="analogy-card">
    <div class="analogy-title">💡 Why "Smart Overlapping" is a Lifesaver</div>
    <p>
        Imagine you have this sentence: <em>"The secret password for the vault is <strong>[end of card 1]</strong> ... <strong>[start of card 2]</strong> banana123."</em>
    </p>
    <p>
        If you cut text like scissors cutting paper, you break important thoughts in half! That's why we added <strong>200 characters of overlap</strong>. The end of card 1 and the start of card 2 share a couple of sentences. It's like overlapping tiles on a roof so water (or meaning) never leaks through the crack!
    </p>
</div>

<h3>Step 3: The Secret Sauce — Embeddings (<code>vector_store.py</code>)</h3>
<p>
    Computers don't understand words like <em>"dog"</em>, <em>"puppy"</em>, or <em>"canine"</em>. But they understand numbers!
</p>
<p>
    We use an AI model called <code>all-MiniLM-L6-v2</code>. Its only job is to read an index card and turn its <strong>meaning</strong> into a list of <strong>384 numbers</strong>.
</p>
<ul>
    <li>If card A says: <em>"Python is a coding language used to build apps."</em></li>
    <li>And card B says: <em>"Software developers use Python to write programs."</em></li>
</ul>
<p>
    Even though they don't use the same exact words, their 384 numbers will be almost identical! Think of it like <strong>GPS coordinates for ideas</strong>. Words with similar meanings land right next to each other on the map.
</p>

<h3>Step 4: The Superfast Librarian — FAISS (<code>vector_store.py</code>)</h3>
<p>
    Now you have dozens of index cards, each with 384 numbers. How do you find the right one when the user asks a question?
</p>
<p>
    Enter <strong>FAISS</strong> (invented by Facebook engineers). It is like the world's fastest librarian. When you ask: <em>"How do I create a variable?"</em>, FAISS turns your question into 384 numbers and instantly finds the 3 index cards whose numbers are closest to your question's numbers. It does this in less than <strong>0.005 seconds</strong>!
</p>

<h3>Step 5: The Master Tutor — Groq + Qwen (<code>llm.py</code>)</h3>
<p>
    Now we take those 3 index cards and send them over the internet to <strong>Groq</strong>, running the <code>qwen/qwen3.8-27b</code> AI model.
</p>
<p>
    Groq uses crazy-fast microchips (called LPUs) that generate words at lightning speed (300+ words per second). We whisper to the AI:
</p>
<div class="simple-box">
    <em>"Here is some text from the user's PDF: [Top 3 cards]. The user wants to know: '[User's question]'. Explain it simply. If the answer is NOT in these cards, just say 'I couldn't find it in the PDF'. Do not guess!"</em>
</div>
<p>
    The AI reads the cards, writes a clear answer, and sends it back to your screen.
</p>

<!-- SECTION 3: THE BUGS AND HOW WE SOLVED THEM -->
<div class="page-break"></div>
<h1>3. The Dramas & Bugs We Fought (The Real Engineering Story)</h1>

<p>
    Nobody builds software that works on the first try. Here is the true story of the 4 major road bumps we hit and how we figured them out. This is the stuff that makes you look like a seasoned engineer when talking to people:
</p>

<div class="bug-card">
    <div class="bug-title">💥 Drama #1: The Python "Indentation Trap" in the Original Code</div>
    <p><strong>What happened:</strong> In the old prototype file (<code>rag.py</code>), the code was acting totally erratic. Sometimes it forgot what we were talking about, or citations were blank.</p>
    <p><strong>The realization:</strong> In Python, indentation (spaces at the start of a line) defines which code belongs inside a loop. Several lines that collected search results had accidentally slipped out of the loop and were sitting at the very bottom of the file! The program was only collecting answers once, instead of refreshing them for every question.</p>
    <p><strong>How we fixed it:</strong> We put all the logic neatly inside the loop and later split the whole file into clean, modular files (<code>pdf_utils.py</code>, <code>chunking.py</code>, <code>vector_store.py</code>, <code>llm.py</code>). Suddenly, everything was clean and maintainable.</p>
</div>

<div class="bug-card">
    <div class="bug-title">💥 Drama #2: The "Ghost Model" 404 Error</div>
    <p><strong>What happened:</strong> We finished building the website and deployed it online. The PDF uploaded great, but the moment we asked a question, a big red error popped up: <code>Error 404 - Not Found</code>.</p>
    <p><strong>The realization:</strong> A 404 error means <em>"the thing you asked for doesn't exist"</em>. We were asking the Groq server for a model called <code>llama-3.3-70b-versatile</code>. But AI cloud providers change their available models all the time without warning. Groq had quietly discontinued that preview model name!</p>
    <p><strong>How we fixed it:</strong> We ran a quick script that asked Groq: <em>"Hey, tell us exactly what models you currently have in stock right now."</em> It gave us a list. We tested the top contenders and found that <code>qwen/qwen3.8-27b</code> is blazingly fast, super smart, and 100% active. We switched our code to use it, and the 404 vanished.</p>
</div>

<div class="bug-card">
    <div class="bug-title">💥 Drama #3: The "Greedy Token" 429 Rate Limit</div>
    <p><strong>What happened:</strong> Right after fixing the 404, we asked a question, and bam: <code>Error 429 - Request too large... Limit 1000, Requested 1024</code>.</p>
    <p><strong>The realization:</strong> Groq's free account has a rule: you cannot generate more than 1,000 words/tokens in a single minute for that model. In our code, we had written <code>max_tokens=1024</code>. Even though our answer was only going to be 50 words long, Groq saw the number 1,024 and said: <em>"Whoa there! You might ask for 1,024, which is over my 1,000 limit, so I refuse to even start!"</em></p>
    <p><strong>How we fixed it:</strong> We changed <code>max_tokens=1024</code> to <code>max_tokens=512</code>. 512 tokens is about 350 words (plenty for a thorough explanation), and it easily fits inside the 1,000-token limit. We ran our tests, and answers started flowing instantly!</p>
</div>

<div class="bug-card">
    <div class="bug-title">💥 Drama #4: The Blank Dark Screen on Launch</div>
    <p><strong>What happened:</strong> When we first deployed the website on Streamlit Cloud, opening the URL showed a lonely, blank dark screen with no obvious clue of what to do next.</p>
    <p><strong>The realization:</strong> When the website first loads, there is no PDF in memory yet. The code reached a stopping point and paused, but didn't show any welcome message or instructions.</p>
    <p><strong>How we fixed it:</strong> We added a welcoming "Getting Started" card in the center of the screen with 3 clear steps: <em>1. Upload PDF ➔ 2. Process Document ➔ 3. Ask Questions</em>, with an arrow pointing straight to the sidebar file uploader.</p>
</div>

<!-- SECTION 4: CHEAT SHEET -->
<div class="page-break"></div>
<h1>4. Plain-English Cheat Sheet: Technical Words Made Simple</h1>

<p>
    Next time someone throws fancy AI buzzwords at you, here is what they actually mean in real life:
</p>

<table>
    <thead>
        <tr>
            <th>Buzzword</th>
            <th>What people say</th>
            <th>What it ACTUALLY means in plain English</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><strong>RAG</strong></td>
            <td>Retrieval-Augmented Generation</td>
            <td>An "Open-Book Exam" for AI. Giving the AI the exact cheat-sheet pages before it answers, so it never has to guess or make things up.</td>
        </tr>
        <tr>
            <td><strong>Embeddings</strong></td>
            <td>High-dimensional dense vector representations</td>
            <td>Translating text into "GPS coordinates for ideas". Similar thoughts get placed right next to each other on the map.</td>
        </tr>
        <tr>
            <td><strong>Chunking</strong></td>
            <td>Text segmentation with semantic boundary overlap</td>
            <td>Cutting a long book into bite-sized index cards, with a tiny overlap between cards so sentences don't get cut in half.</td>
        </tr>
        <tr>
            <td><strong>FAISS</strong></td>
            <td>Facebook AI Similarity Search</td>
            <td>A supersonic librarian that can search through thousands of index cards in 5 milliseconds to find the cards closest to your question.</td>
        </tr>
        <tr>
            <td><strong>Tokens</strong></td>
            <td>Sub-word lexical units of tokenization</td>
            <td>Building blocks of words. As a rule of thumb, 1 token is about 3/4 of a word (100 tokens ≈ 75 words).</td>
        </tr>
        <tr>
            <td><strong>Hallucination</strong></td>
            <td>Stochastic generative confabulation</td>
            <td>When an AI sounds 100% confident, but is completely making stuff up.</td>
        </tr>
        <tr>
            <td><strong>Streamlit</strong></td>
            <td>A reactive web framework for Python</td>
            <td>A tool that lets you build a full web application with buttons, sliders, and chat boxes using just Python—no HTML or JavaScript needed.</td>
        </tr>
        <tr>
            <td><strong>Groq LPU</strong></td>
            <td>Language Processing Unit accelerator</td>
            <td>A custom computer chip designed specifically for AI words, making responses appear almost instantly instead of typing like a slow turtle.</td>
        </tr>
    </tbody>
</table>

<!-- SECTION 5: HOW TO TALK ABOUT THIS PROJECT -->
<h1>5. How to Talk About This Project With Pride</h1>

<p>
    If you're talking to a recruiter, colleague, or friend, here is how you can describe what you built without getting tongue-tied:
</p>

<div class="story-card">
    <div class="story-title">🗣️ The Script: How to explain your project in 60 seconds</div>
    <p>
        <em>"I built a project called <strong>KnowAI</strong>. It's a live web application that lets you upload any PDF document and chat with it in natural language.</em>
    </p>
    <p>
        <em>Instead of just asking a regular AI to guess answers, I built an end-to-end <strong>RAG pipeline</strong>. When you upload a document, my system cuts it into smart, overlapping chunks, translates them into mathematical vector embeddings, and stores them in a FAISS index.</em>
    </p>
    <p>
        <em>When you ask a question, the system searches the index in under 10 milliseconds, finds the top relevant passages, and feeds them into a high-speed Groq AI model with strict instructions to only answer from the document.</em>
    </p>
    <p>
        <em>I built the backend in Python, the frontend in Streamlit, and deployed it live to the cloud. I also worked through real production challenges along the way—like handling API rate limits, deprecations, and boundary preservation in text chunking."</em>
    </p>
</div>

<div class="simple-box" style="text-align: center; margin-top: 30px; background: #eef2ff; border-color: #c7d2fe;">
    <h3 style="color: #3730a3; margin: 0 0 6px 0;">🎉 You Now Know This Project In and Out!</h3>
    <p style="margin: 0; color: #4338ca; font-size: 9.5pt;">
        You understand the concepts, the code, the bugs, and the fixes. Everything is working live on the web at <strong>knowai-kabeerak100.streamlit.app</strong>.
    </p>
</div>

</body>
</html>
"""

def generate_laymans_pdf():
    html_file = os.path.abspath("KnowAI_Beginners_Guide_Laymans_Terms.html")
    pdf_file = os.path.abspath("KnowAI_Beginners_Guide_Laymans_Terms.pdf")

    # 1. Write the HTML file
    print("Writing Layman's Terms HTML guide...")
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(HTML_CONTENT)
    print(f"HTML generated at: {html_file}")

    # 2. Locate Chrome or Edge
    chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    if not os.path.exists(chrome_path):
        edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
        if os.path.exists(edge_path):
            chrome_path = edge_path
        else:
            print("ERROR: Neither Chrome nor Edge could be located.")
            sys.exit(1)

    print(f"Using browser at: {chrome_path}")

    # 3. Invoke headless browser
    cmd = [
        chrome_path,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_file}",
        html_file
    ]

    print("Rendering high-fidelity Layman's PDF...")
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    print("Return code:", res.returncode)
    if res.stderr:
        print("Browser log:", res.stderr.strip())

    if os.path.exists(pdf_file) and os.path.getsize(pdf_file) > 1000:
        size_kb = os.path.getsize(pdf_file) / 1024
        print(f"SUCCESS: Layman's PDF created at {pdf_file} ({size_kb:.1f} KB)")
    else:
        print("ERROR: PDF was not generated or is empty.")
        sys.exit(1)

if __name__ == "__main__":
    generate_laymans_pdf()
