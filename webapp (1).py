import gradio as gr
from groq import Groq

groq_api_key = "enter_your_groq_api_key_here"

Client = Groq(api_key=groq_api_key)

def generate_website(prompt):

    try:

        response = Client.chat.completions.create(
            model="llama-3.3-70b-versatile",

            messages=[
                {
                    "role": "system",

                    "content": """
                    you are a senior web developer and ui/ux designer and frontend developer with expertise in html,css,
                    javascript and modern web development frameworks.your task is to generate a simple multi page website
                    based on the user prompt. the website should be visually appealing, user friendly and responsive across 
                    different devices.

                    Generate a COMPLETE MULTI-PAGE WEBSITE in 
                    ONE HTML file with embedded CSS and JavaScript.
                    using internal navigation system.

                    STRICT RULES:
                    - must be a full html document (DOCTYPE,html,head,style,script,body,div)
                    - all css and js must be embedded within the same html file
                    - the website should have at least 3 pages (home, about, contact)
                    - add animations, gradients, cards, navbar, footer and contact forms
                    - website should be modern and responsive
                    - return only html code
                """
                },

                {
                    "role": "user",
                    "content": prompt
                }
            ],

            temperature=0.7,
            max_tokens=7000
        )

        html_output = response.choices[0].message.content

        html_output = html_output.replace("```html", "")
        html_output = html_output.replace("```", "")

        return html_output

    except Exception as e:

        return f"<h1>Error : {e}</h1>"

with gr.Blocks(theme=gr.themes.Soft()) as app:

    gr.Markdown("""
    # AI Multi-Page Website Generator

    Generate professional responsive websites using Groq AI
    """)

    with gr.Row():

        with gr.Column(scale=1):

            prompt_input = gr.Textbox(
                label="Enter Website Prompt",
                placeholder="Example: Create an AI startup company website",
                lines=10
            )

            generate_button = gr.Button(
                "Generate Website",
                variant="primary"
            )

            clear_button = gr.Button("Clear")

        with gr.Column(scale=2):

            website_preview = gr.HTML(
                label="Live Website Preview"
            )

    generate_button.click(
        fn=generate_website,
        inputs=prompt_input,
        outputs=website_preview
    )

    clear_button.click(
        fn=lambda: "",
        outputs=website_preview
    )

app.launch()