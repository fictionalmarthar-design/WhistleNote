WHISTLENOTE v1.0 — LOCAL AI STARTER
==================================
This is the existing v0.8 interface with the embedded logo, emerald ribbon,
Liquid Glass controls, and translation workspace, connected to a Python server.
This is for local development, NOT public hosting.

WINDOWS SETUP (one time)
1. Install Python 3.10 or later from https://www.python.org/downloads/.
   On the installer, enable Add Python to PATH if offered.
2. Install Ollama from https://ollama.com/download/windows and open it.
3. Open Command Prompt (search for cmd in the Start menu). Enter:
      ollama pull qwen3:4b
   This downloads the AI model (~2.5 GB). It is not bundled in this ZIP.
4. Extract the ZIP (right-click > Extract All). In the extracted project folder,
   double-click Install_Document_Support.bat if you want PDF and DOCX support.
5. Double-click Start_Windows.bat. The browser should open automatically.
   If not, visit http://127.0.0.1:8765/ in Chrome or Edge.
   Leave the black server window and Ollama running. Ctrl+C stops the server.

USING IT
Home: paste text or attach a TXT, PDF or DOCX; choose a mode and click Get clarity.
The AI model status is shown at the bottom. Refresh after downloading the model.
Live Translation: choose two languages, type or speak, then translate or listen.
Both people must consent before using microphone features. The browser may send
speech data to an external provider; installed voices and browser support vary.
Text processing uses the local model. This app does not save source text or
translation history to disk. The conversation log exists only for the session.

LIMITS
- 30 selectable languages, not 30 verified speech/translation capabilities.
- Turn-based translation, not simultaneous interpreting. Slow hardware may lag.
- AI can make mistakes, especially with less common languages and complex text.
- Files: 8 MB, PDFs up to 50 pages, extracted text up to 16,000 characters.
  Scanned PDFs, images, OCR and password-protected PDFs are not supported.
- History, Saved and Settings remain interface placeholders (motion toggle works).
- No accounts, public deployment, billing, database or cross-device calls yet.
- Local model download needs internet; local inference does not require paid APIs.
- This Python development server is loopback-only. Do not expose it publicly.

TESTING
Run python test_server.py after installing document support. Nine integration
checks passed using simulated Ollama responses; actual inference and speech were
not tested. JavaScript syntax checks passed. Browser navigation was blocked by
the test environment, so visual rendering and click-through remain unverified.

FILES
frontend/index.html — frontend (the actual v0.8 design, connected to APIs)
server.py — backend (serves website, reads documents, calls local AI)
requirements.txt — optional PDF and DOCX libraries
Start_Windows.bat — starts the website
Install_Document_Support.bat — installs document libraries
test_server.py — integration tests with simulated AI

THIRD-PARTY MODEL
Qwen3:4b is an Apache-2.0 licensed model from the Qwen team, downloaded separately
through Ollama. https://ollama.com/library/qwen3:4b
Keep applicable third-party notices and licenses if redistributing components.
The Python document libraries and Ollama are separately licensed dependencies.
