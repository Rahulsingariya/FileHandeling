import streamlit as st
import os
import json
import csv
import io
import base64
from datetime import datetime
import zipfile

# ─── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="File Handler Pro",
    page_icon="🗂️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&family=Syne:wght@400;600;800&display=swap');

:root {
    --bg: #0d0f14;
    --surface: #161923;
    --border: #252b38;
    --accent: #00e5ff;
    --accent2: #ff6b35;
    --accent3: #b388ff;
    --text: #e8eaf0;
    --muted: #6b7280;
    --success: #00e676;
    --error: #ff5252;
}

html, body, [class*="css"] {
    font-family: 'Syne', sans-serif;
    background-color: var(--bg);
    color: var(--text);
}

.stApp { background-color: var(--bg); }

/* Sidebar */
[data-testid="stSidebar"] {
    background: var(--surface) !important;
    border-right: 1px solid var(--border);
}
[data-testid="stSidebar"] * { color: var(--text) !important; }

/* Headings */
h1, h2, h3 { font-family: 'Syne', sans-serif !important; }

.hero-title {
    font-family: 'Syne', sans-serif;
    font-size: 2.8rem;
    font-weight: 800;
    background: linear-gradient(90deg, var(--accent), var(--accent3));
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 0.2rem;
}
.hero-sub {
    color: var(--muted);
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.85rem;
    margin-bottom: 2rem;
}

.card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.5rem;
    margin-bottom: 1rem;
}
.card-accent-left {
    border-left: 3px solid var(--accent);
}
.card-accent-orange {
    border-left: 3px solid var(--accent2);
}
.card-accent-purple {
    border-left: 3px solid var(--accent3);
}

.tag {
    display: inline-block;
    background: rgba(0,229,255,0.1);
    color: var(--accent);
    border: 1px solid rgba(0,229,255,0.3);
    border-radius: 4px;
    padding: 2px 8px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.75rem;
    margin-right: 4px;
}
.tag-orange {
    background: rgba(255,107,53,0.1);
    color: var(--accent2);
    border-color: rgba(255,107,53,0.3);
}
.tag-purple {
    background: rgba(179,136,255,0.1);
    color: var(--accent3);
    border-color: rgba(179,136,255,0.3);
}

.stat-box {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 1rem;
    text-align: center;
}
.stat-number {
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.8rem;
    font-weight: 700;
    color: var(--accent);
}
.stat-label {
    font-size: 0.75rem;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 0.1em;
}

.file-line {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0.6rem 0.8rem;
    border-radius: 6px;
    border: 1px solid var(--border);
    margin-bottom: 0.4rem;
    background: rgba(255,255,255,0.02);
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.82rem;
}

.section-title {
    font-family: 'Syne', sans-serif;
    font-size: 1.1rem;
    font-weight: 600;
    color: var(--text);
    margin-bottom: 1rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

/* Buttons */
.stButton > button {
    background: transparent !important;
    border: 1px solid var(--accent) !important;
    color: var(--accent) !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.82rem !important;
    border-radius: 6px !important;
    transition: all 0.2s !important;
}
.stButton > button:hover {
    background: rgba(0,229,255,0.1) !important;
    box-shadow: 0 0 16px rgba(0,229,255,0.2) !important;
}

/* Inputs */
.stTextInput input, .stTextArea textarea, .stSelectbox select {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    color: var(--text) !important;
    border-radius: 6px !important;
    font-family: 'JetBrains Mono', monospace !important;
}
.stTextInput input:focus, .stTextArea textarea:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 1px var(--accent) !important;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background: var(--surface) !important;
    border: 2px dashed var(--border) !important;
    border-radius: 10px !important;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: transparent !important;
    border-bottom: 1px solid var(--border) !important;
    gap: 0 !important;
}
.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    color: var(--muted) !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.82rem !important;
    padding: 0.7rem 1.2rem !important;
    border-radius: 0 !important;
    border-bottom: 2px solid transparent !important;
}
.stTabs [aria-selected="true"] {
    color: var(--accent) !important;
    border-bottom-color: var(--accent) !important;
}

/* Code blocks */
code, pre {
    font-family: 'JetBrains Mono', monospace !important;
    background: #0a0c10 !important;
    border: 1px solid var(--border) !important;
    border-radius: 6px !important;
    color: var(--accent) !important;
}

/* Scrollbar */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: var(--bg); }
::-webkit-scrollbar-thumb { background: var(--border); border-radius: 3px; }

/* Radio */
.stRadio label { color: var(--text) !important; }
.stRadio [data-testid="stMarkdownContainer"] { color: var(--muted) !important; }

/* Divider */
hr { border-color: var(--border) !important; }

/* Alerts */
.stSuccess { background: rgba(0,230,118,0.08) !important; border-color: var(--success) !important; }
.stError { background: rgba(255,82,82,0.08) !important; border-color: var(--error) !important; }
.stInfo { background: rgba(0,229,255,0.06) !important; border-color: var(--accent) !important; }
.stWarning { background: rgba(255,107,53,0.08) !important; border-color: var(--accent2) !important; }
</style>
""", unsafe_allow_html=True)

# ─── Helpers ───────────────────────────────────────────────────────────────────
WORKSPACE = "workspace_files"
os.makedirs(WORKSPACE, exist_ok=True)

def ws(path): return os.path.join(WORKSPACE, path)

def list_workspace():
    files = []
    for f in os.listdir(WORKSPACE):
        fp = ws(f)
        if os.path.isfile(fp):
            stat = os.stat(fp)
            files.append({
                "name": f,
                "size": stat.st_size,
                "modified": datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d %H:%M"),
                "ext": os.path.splitext(f)[1].lower(),
            })
    return sorted(files, key=lambda x: x["modified"], reverse=True)

def fmt_size(b):
    if b < 1024: return f"{b} B"
    elif b < 1048576: return f"{b/1024:.1f} KB"
    else: return f"{b/1048576:.1f} MB"

def ext_tag(ext):
    colors = {".txt":"", ".json":"tag-purple", ".csv":"tag-orange", ".py":"", ".md":"tag-purple"}
    cls = colors.get(ext, "tag-orange")
    return f'<span class="tag {cls}">{ext or "???"}</span>'

def get_download_link(filepath, label="⬇ Download"):
    with open(filepath, "rb") as f:
        data = f.read()
    b64 = base64.b64encode(data).decode()
    fname = os.path.basename(filepath)
    mime = "text/plain"
    href = f'<a href="data:{mime};base64,{b64}" download="{fname}" style="color:#00e5ff;font-family:JetBrains Mono,monospace;font-size:0.82rem;text-decoration:none;border:1px solid rgba(0,229,255,0.3);padding:4px 12px;border-radius:4px;">{label}</a>'
    return href

# ─── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🗂️ File Handler Pro")
    st.markdown("---")
    files = list_workspace()
    st.markdown(f"**Workspace** · `{WORKSPACE}/`")
    st.markdown(f"<div class='stat-number'>{len(files)}</div><div class='stat-label'>files stored</div>", unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("**Operations**")
    section = st.radio("", [
        "📄 Create & Write",
        "📖 Read & View",
        "✏️ Edit & Append",
        "📤 Upload Files",
        "🔍 Search & Filter",
        "🗑️ Delete Files",
        "📦 Bulk Operations",
        "🔄 Convert Formats",
    ], label_visibility="collapsed")
    st.markdown("---")
    st.markdown('<span style="color:#6b7280;font-size:0.75rem;font-family:JetBrains Mono,monospace;">Python File Handling Project</span>', unsafe_allow_html=True)

# ─── Header ────────────────────────────────────────────────────────────────────
st.markdown('<div class="hero-title">File Handler Pro</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-sub">// python file handling · read · write · append · search · convert</div>', unsafe_allow_html=True)

# ─── Workspace Stats ───────────────────────────────────────────────────────────
files = list_workspace()
total_size = sum(f["size"] for f in files)
exts = list(set(f["ext"] for f in files))

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(f'<div class="stat-box"><div class="stat-number">{len(files)}</div><div class="stat-label">Total Files</div></div>', unsafe_allow_html=True)
with col2:
    st.markdown(f'<div class="stat-box"><div class="stat-number">{fmt_size(total_size)}</div><div class="stat-label">Total Size</div></div>', unsafe_allow_html=True)
with col3:
    st.markdown(f'<div class="stat-box"><div class="stat-number">{len(exts)}</div><div class="stat-label">File Types</div></div>', unsafe_allow_html=True)
with col4:
    st.markdown(f'<div class="stat-box"><div class="stat-number">{WORKSPACE}</div><div class="stat-label">Workspace</div></div>', unsafe_allow_html=True)

st.markdown("---")

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION: Create & Write
# ═══════════════════════════════════════════════════════════════════════════════
if section == "📄 Create & Write":
    st.markdown('<div class="section-title">📄 Create & Write File</div>', unsafe_allow_html=True)
    col1, col2 = st.columns([1, 2])
    with col1:
        fname = st.text_input("File Name", placeholder="notes.txt")
        ftype = st.selectbox("File Type", [".txt", ".csv", ".json", ".md", ".py", ".log"])
        write_mode = st.radio("Write Mode", ["Overwrite (w)", "Append (a)"])

    with col2:
        content = st.text_area("File Content", height=250, placeholder="Start typing your content here...")

    if st.button("💾 Save File"):
        if not fname:
            st.error("Please enter a file name.")
        else:
            full_name = fname if "." in fname else fname + ftype
            mode = "w" if "Overwrite" in write_mode else "a"
            try:
                with open(ws(full_name), mode, encoding="utf-8") as f:
                    f.write(content)
                action = "Created" if mode == "w" else "Appended to"
                st.success(f"✅ {action} **{full_name}** ({fmt_size(len(content.encode()))})")

                st.markdown("**Python code used:**")
                st.code(f"""# File Handling - Write Operation
filename = "{full_name}"
mode = "{mode}"  # 'w' = overwrite, 'a' = append

with open(filename, mode, encoding="utf-8") as f:
    f.write(content)

print(f"File '{{filename}}' saved successfully!")
""", language="python")
            except Exception as e:
                st.error(f"Error: {e}")

    # Show template generators
    st.markdown("---")
    st.markdown('<div class="section-title">⚡ Quick Templates</div>', unsafe_allow_html=True)
    tc1, tc2, tc3 = st.columns(3)
    with tc1:
        if st.button("📋 Sample CSV"):
            sample = "Name,Age,City\nAlice,28,Mumbai\nBob,32,Delhi\nCarla,25,Pune\n"
            with open(ws("sample.csv"), "w") as f:
                f.write(sample)
            st.success("Created sample.csv")
    with tc2:
        if st.button("🔷 Sample JSON"):
            data = {"project": "File Handling", "language": "Python", "framework": "Streamlit", "version": "1.0"}
            with open(ws("sample.json"), "w") as f:
                json.dump(data, f, indent=2)
            st.success("Created sample.json")
    with tc3:
        if st.button("📝 Sample Log"):
            lines = [f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] INFO App started\n",
                     f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] DEBUG Processing files\n",
                     f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] INFO Done\n"]
            with open(ws("app.log"), "w") as f:
                f.writelines(lines)
            st.success("Created app.log")

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION: Read & View
# ═══════════════════════════════════════════════════════════════════════════════
elif section == "📖 Read & View":
    st.markdown('<div class="section-title">📖 Read & View File</div>', unsafe_allow_html=True)
    files = list_workspace()
    if not files:
        st.info("No files in workspace. Create some files first!")
    else:
        fnames = [f["name"] for f in files]
        selected = st.selectbox("Select File to Read", fnames)
        if selected:
            filepath = ws(selected)
            ext = os.path.splitext(selected)[1].lower()
            col1, col2 = st.columns([3, 1])
            with col1:
                read_method = st.radio("Read Method", ["read() — entire file", "readlines() — list of lines", "readline() — first line", "Line by line (for loop)"])
            with col2:
                st.markdown(f"**Size:** {fmt_size(os.path.getsize(filepath))}")
                st.markdown(f"**Type:** {ext or 'unknown'}")
                st.markdown(get_download_link(filepath), unsafe_allow_html=True)

            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    raw = f.read()

                if "read()" in read_method:
                    st.text_area("File Content (read())", raw, height=300)
                    st.code(f'with open("{selected}", "r", encoding="utf-8") as f:\n    content = f.read()', language="python")

                elif "readlines()" in read_method:
                    lines = raw.splitlines(keepends=True)
                    st.markdown(f"**{len(lines)} lines**")
                    for i, line in enumerate(lines[:50], 1):
                        st.markdown(f'<div class="file-line"><span style="color:#6b7280;">L{i:03d}</span><span style="flex:1;margin-left:1rem;">{line.rstrip()}</span></div>', unsafe_allow_html=True)
                    if len(lines) > 50:
                        st.info(f"Showing first 50 of {len(lines)} lines.")
                    st.code(f'with open("{selected}", "r") as f:\n    lines = f.readlines()\nfor line in lines:\n    print(line, end="")', language="python")

                elif "readline()" in read_method:
                    first = raw.split("\n")[0]
                    st.text_area("First Line (readline())", first, height=80)
                    st.code(f'with open("{selected}", "r") as f:\n    first_line = f.readline()\nprint(first_line)', language="python")

                elif "for loop" in read_method:
                    lines = raw.splitlines()
                    st.markdown(f"**{len(lines)} lines read via loop:**")
                    for i, line in enumerate(lines[:30], 1):
                        st.markdown(f'<div class="file-line"><span style="color:#00e5ff;">→</span><span style="margin-left:0.8rem;">{line}</span></div>', unsafe_allow_html=True)
                    st.code(f'with open("{selected}", "r") as f:\n    for line in f:\n        print(line.strip())', language="python")

                # Special rendering
                if ext == ".json":
                    try:
                        data = json.loads(raw)
                        st.markdown("**JSON Preview:**")
                        st.json(data)
                    except: pass
                elif ext == ".csv":
                    try:
                        df_data = list(csv.reader(io.StringIO(raw)))
                        if df_data:
                            st.markdown("**CSV Preview:**")
                            import pandas as pd
                            df = pd.DataFrame(df_data[1:], columns=df_data[0])
                            st.dataframe(df, use_container_width=True)
                    except: pass

            except Exception as e:
                st.error(f"Error reading file: {e}")

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION: Edit & Append
# ═══════════════════════════════════════════════════════════════════════════════
elif section == "✏️ Edit & Append":
    st.markdown('<div class="section-title">✏️ Edit & Append</div>', unsafe_allow_html=True)
    files = list_workspace()
    if not files:
        st.info("No files in workspace yet.")
    else:
        selected = st.selectbox("Select File", [f["name"] for f in files])
        if selected:
            filepath = ws(selected)
            tab1, tab2, tab3 = st.tabs(["✏️ Full Edit", "➕ Append Text", "🔁 Find & Replace"])

            with tab1:
                try:
                    with open(filepath, "r", encoding="utf-8") as f:
                        current = f.read()
                    edited = st.text_area("Edit Content", current, height=300)
                    if st.button("💾 Save Changes"):
                        with open(filepath, "w", encoding="utf-8") as f:
                            f.write(edited)
                        st.success("File updated successfully!")
                        st.code(f'with open("{selected}", "w", encoding="utf-8") as f:\n    f.write(new_content)', language="python")
                except Exception as e:
                    st.error(str(e))

            with tab2:
                append_text = st.text_area("Text to Append", height=150, placeholder="This will be added at the end of the file...")
                add_newline = st.checkbox("Add newline before appending", value=True)
                if st.button("➕ Append to File"):
                    try:
                        with open(filepath, "a", encoding="utf-8") as f:
                            if add_newline:
                                f.write("\n")
                            f.write(append_text)
                        st.success("Text appended successfully!")
                        st.code(f'with open("{selected}", "a", encoding="utf-8") as f:\n    f.write("\\n")\n    f.write(new_text)', language="python")
                    except Exception as e:
                        st.error(str(e))

            with tab3:
                c1, c2 = st.columns(2)
                with c1:
                    find_str = st.text_input("Find", placeholder="old text")
                with c2:
                    replace_str = st.text_input("Replace with", placeholder="new text")
                case_sensitive = st.checkbox("Case sensitive", value=True)
                if st.button("🔁 Replace All"):
                    try:
                        with open(filepath, "r", encoding="utf-8") as f:
                            content = f.read()
                        if case_sensitive:
                            count = content.count(find_str)
                            new_content = content.replace(find_str, replace_str)
                        else:
                            import re
                            count = len(re.findall(re.escape(find_str), content, re.IGNORECASE))
                            new_content = re.sub(re.escape(find_str), replace_str, content, flags=re.IGNORECASE)
                        with open(filepath, "w", encoding="utf-8") as f:
                            f.write(new_content)
                        st.success(f"Replaced {count} occurrence(s).")
                    except Exception as e:
                        st.error(str(e))

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION: Upload Files
# ═══════════════════════════════════════════════════════════════════════════════
elif section == "📤 Upload Files":
    st.markdown('<div class="section-title">📤 Upload Files to Workspace</div>', unsafe_allow_html=True)
    uploaded = st.file_uploader("Drop files here", accept_multiple_files=True, type=["txt", "csv", "json", "md", "py", "log", "xml", "html"])
    if uploaded:
        for uf in uploaded:
            save_path = ws(uf.name)
            with open(save_path, "wb") as f:
                f.write(uf.read())
        st.success(f"✅ Uploaded {len(uploaded)} file(s) to workspace!")
        st.code("""# File upload handling in Python (Streamlit)
uploaded_file = st.file_uploader("Choose a file")
if uploaded_file is not None:
    bytes_data = uploaded_file.read()
    with open("saved_file.txt", "wb") as f:
        f.write(bytes_data)
    print("File saved!")""", language="python")

    st.markdown("---")
    st.markdown("**Files in Workspace:**")
    for f in list_workspace():
        st.markdown(f'<div class="file-line">{ext_tag(f["ext"])} <span style="flex:1;margin-left:0.5rem;">{f["name"]}</span><span style="color:#6b7280;">{fmt_size(f["size"])} · {f["modified"]}</span></div>', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION: Search & Filter
# ═══════════════════════════════════════════════════════════════════════════════
elif section == "🔍 Search & Filter":
    st.markdown('<div class="section-title">🔍 Search & Filter</div>', unsafe_allow_html=True)
    tab1, tab2 = st.tabs(["🔍 Search Inside Files", "📁 Filter by Type/Name"])

    with tab1:
        query = st.text_input("Search query", placeholder="Enter keyword to search...")
        case_s = st.checkbox("Case sensitive", value=False)
        if st.button("🔍 Search") and query:
            results = []
            for f in list_workspace():
                try:
                    with open(ws(f["name"]), "r", encoding="utf-8") as file:
                        lines = file.readlines()
                    for i, line in enumerate(lines, 1):
                        match_line = line if case_s else line.lower()
                        match_q = query if case_s else query.lower()
                        if match_q in match_line:
                            results.append((f["name"], i, line.strip()))
                except: pass
            if results:
                st.success(f"Found {len(results)} match(es) across {len(set(r[0] for r in results))} file(s)")
                for fname, lineno, line in results:
                    highlighted = line.replace(query, f"**{query}**") if case_s else line
                    st.markdown(f'<div class="file-line">{ext_tag(os.path.splitext(fname)[1])} <span style="color:#00e5ff;">{fname}</span><span style="color:#6b7280;margin-left:0.5rem;">L{lineno}</span><span style="margin-left:1rem;font-size:0.78rem;">{line[:80]}...</span></div>', unsafe_allow_html=True)
            else:
                st.warning("No matches found.")
            st.code(f"""# Search inside files
import os
query = "{query}"
for filename in os.listdir("workspace_files"):
    with open(filename, "r") as f:
        for i, line in enumerate(f, 1):
            if query.lower() in line.lower():
                print(f"{{filename}} L{{i}}: {{line.strip()}}")
""", language="python")

    with tab2:
        col1, col2 = st.columns(2)
        with col1:
            filter_ext = st.multiselect("Filter by extension", [".txt", ".csv", ".json", ".md", ".py", ".log"])
        with col2:
            name_filter = st.text_input("Name contains", placeholder="e.g. sample")
        all_files = list_workspace()
        filtered = all_files
        if filter_ext:
            filtered = [f for f in filtered if f["ext"] in filter_ext]
        if name_filter:
            filtered = [f for f in filtered if name_filter.lower() in f["name"].lower()]
        st.markdown(f"**{len(filtered)} file(s) found**")
        for f in filtered:
            st.markdown(f'<div class="file-line">{ext_tag(f["ext"])} {f["name"]} <span style="color:#6b7280;margin-left:auto;">{fmt_size(f["size"])} · {f["modified"]}</span></div>', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION: Delete Files
# ═══════════════════════════════════════════════════════════════════════════════
elif section == "🗑️ Delete Files":
    st.markdown('<div class="section-title">🗑️ Delete Files</div>', unsafe_allow_html=True)
    files = list_workspace()
    if not files:
        st.info("Workspace is empty.")
    else:
        del_file = st.selectbox("Select file to delete", [f["name"] for f in files])
        col1, col2 = st.columns([1, 3])
        with col1:
            if st.button("🗑️ Delete File", type="primary"):
                try:
                    os.remove(ws(del_file))
                    st.success(f"Deleted **{del_file}**")
                    st.code(f'import os\nos.remove("{del_file}")\nprint("File deleted!")', language="python")
                    st.rerun()
                except Exception as e:
                    st.error(str(e))
        with col2:
            st.warning(f"This will permanently delete `{del_file}`")

        st.markdown("---")
        st.markdown("**All files:**")
        for f in files:
            st.markdown(f'<div class="file-line">{ext_tag(f["ext"])} {f["name"]} <span style="color:#6b7280;margin-left:auto;">{fmt_size(f["size"])}</span></div>', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION: Bulk Operations
# ═══════════════════════════════════════════════════════════════════════════════
elif section == "📦 Bulk Operations":
    st.markdown('<div class="section-title">📦 Bulk Operations</div>', unsafe_allow_html=True)
    tab1, tab2, tab3 = st.tabs(["📊 File Stats", "🗜️ ZIP Archive", "📋 Copy & Rename"])

    with tab1:
        files = list_workspace()
        if files:
            import pandas as pd
            df = pd.DataFrame(files)
            st.dataframe(df[["name", "size", "modified", "ext"]], use_container_width=True)
            total = sum(f["size"] for f in files)
            st.markdown(f"**Total:** {len(files)} files · {fmt_size(total)}")
        else:
            st.info("No files yet.")

    with tab2:
        files = list_workspace()
        if files:
            selected_for_zip = st.multiselect("Select files to zip", [f["name"] for f in files], default=[f["name"] for f in files])
            zip_name = st.text_input("ZIP file name", value="archive.zip")
            if st.button("🗜️ Create ZIP"):
                zip_path = ws(zip_name)
                with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
                    for fname in selected_for_zip:
                        zf.write(ws(fname), fname)
                st.success(f"Created {zip_name} with {len(selected_for_zip)} files")
                st.markdown(get_download_link(zip_path, "⬇ Download ZIP"), unsafe_allow_html=True)
                st.code(f"""import zipfile
with zipfile.ZipFile("{zip_name}", "w", zipfile.ZIP_DEFLATED) as zf:
    for filename in files_list:
        zf.write(filename)
print("ZIP created!")""", language="python")

    with tab3:
        files = list_workspace()
        if files:
            src = st.selectbox("Source file", [f["name"] for f in files])
            dst = st.text_input("New name / copy name", placeholder="new_name.txt")
            c1, c2 = st.columns(2)
            with c1:
                if st.button("📋 Copy File"):
                    if dst:
                        import shutil
                        shutil.copy2(ws(src), ws(dst))
                        st.success(f"Copied `{src}` → `{dst}`")
                        st.code(f"import shutil\nshutil.copy2('{src}', '{dst}')", language="python")
            with c2:
                if st.button("✏️ Rename File"):
                    if dst:
                        os.rename(ws(src), ws(dst))
                        st.success(f"Renamed `{src}` → `{dst}`")
                        st.code(f"import os\nos.rename('{src}', '{dst}')", language="python")
                        st.rerun()

# ═══════════════════════════════════════════════════════════════════════════════
# SECTION: Convert Formats
# ═══════════════════════════════════════════════════════════════════════════════
elif section == "🔄 Convert Formats":
    st.markdown('<div class="section-title">🔄 Convert File Formats</div>', unsafe_allow_html=True)
    files = list_workspace()
    convertible = [f["name"] for f in files if f["ext"] in [".csv", ".json", ".txt"]]
    if not convertible:
        st.info("Add some .csv, .json or .txt files to convert.")
    else:
        src_file = st.selectbox("Select source file", convertible)
        ext = os.path.splitext(src_file)[1].lower()
        options = []
        if ext == ".csv": options = ["JSON", "TXT (tab-separated)", "Markdown Table"]
        elif ext == ".json": options = ["CSV", "TXT (pretty print)"]
        elif ext == ".txt": options = ["JSON (list of lines)", "CSV (single column)"]
        target_fmt = st.selectbox("Convert to", options)

        if st.button("🔄 Convert"):
            try:
                src_path = ws(src_file)
                base = os.path.splitext(src_file)[0]

                if ext == ".csv" and target_fmt == "JSON":
                    with open(src_path, "r") as f:
                        reader = csv.DictReader(f)
                        data = list(reader)
                    out_path = ws(base + ".json")
                    with open(out_path, "w") as f:
                        json.dump(data, f, indent=2)
                    st.success(f"Converted to {base}.json")
                    st.json(data[:3])
                    st.code("import csv, json\nwith open('file.csv') as f:\n    data = list(csv.DictReader(f))\nwith open('output.json','w') as f:\n    json.dump(data, f, indent=2)", language="python")

                elif ext == ".csv" and "Markdown" in target_fmt:
                    with open(src_path, "r") as f:
                        rows = list(csv.reader(f))
                    if rows:
                        header = "| " + " | ".join(rows[0]) + " |"
                        sep = "| " + " | ".join(["---"]*len(rows[0])) + " |"
                        body = "\n".join("| " + " | ".join(r) + " |" for r in rows[1:])
                        md = "\n".join([header, sep, body])
                        out_path = ws(base + ".md")
                        with open(out_path, "w") as f:
                            f.write(md)
                        st.success(f"Converted to {base}.md")
                        st.markdown(md)

                elif ext == ".json" and target_fmt == "CSV":
                    with open(src_path, "r") as f:
                        data = json.load(f)
                    if isinstance(data, list) and data:
                        out_path = ws(base + ".csv")
                        with open(out_path, "w", newline="") as f:
                            writer = csv.DictWriter(f, fieldnames=data[0].keys())
                            writer.writeheader()
                            writer.writerows(data)
                        st.success(f"Converted to {base}.csv")
                        st.code("import json, csv\nwith open('file.json') as f:\n    data = json.load(f)\nwith open('output.csv','w') as f:\n    writer = csv.DictWriter(f, fieldnames=data[0].keys())\n    writer.writeheader(); writer.writerows(data)", language="python")
                    else:
                        st.warning("JSON must be a list of objects for CSV conversion.")

                elif ext == ".txt":
                    with open(src_path, "r") as f:
                        lines = f.read().splitlines()
                    if "JSON" in target_fmt:
                        out_path = ws(base + ".json")
                        with open(out_path, "w") as f:
                            json.dump(lines, f, indent=2)
                        st.success(f"Converted to {base}.json")
                        st.json(lines[:5])
                    else:
                        out_path = ws(base + "_converted.csv")
                        with open(out_path, "w", newline="") as f:
                            writer = csv.writer(f)
                            writer.writerow(["line"])
                            for l in lines:
                                writer.writerow([l])
                        st.success(f"Converted to {base}_converted.csv")

            except Exception as e:
                st.error(f"Conversion error: {e}")
