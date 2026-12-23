
import streamlit as st
import streamlit.components.v1 as components


def show_flowchart(title, mermaid_code):

    st.markdown(f"### 📊 {title}")

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <script src="https://cdn.jsdelivr.net/npm/mermaid/dist/mermaid.min.js"></script>

        <style>
            body {{
                background: #171d32;
                color: white;
                font-family: Arial;
            }}

            .mermaid {{
                display: flex;
                justify-content: center;
                padding: 20px;
            }}
        </style>
    </head>

    <body>
        <pre class="mermaid">
{mermaid_code}
        </pre>

        <script>
            mermaid.initialize({{
                startOnLoad: true,
                theme: "dark",
                securityLevel: "strict"
            }});
        </script>
    </body>
    </html>
    """

    components.html(html, height=400, scrolling=True)
