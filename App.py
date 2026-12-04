import gradio as gr

def prepare_video(video):
    if video is None:
        return "Сначала загрузи видео."

    return (
        "Видео получено!\n"
        "Следующий этап — автоматический поиск "
        "интересных моментов и создание клипов."
    )

with gr.Blocks(title="ClipAgent AI") as app:
    gr.Markdown("# ClipAgent AI")
    gr.Markdown("Создание вертикальных видео-клипов с помощью ИИ.")

    video = gr.Video(label="Загрузи своё видео")
    button = gr.Button("Начать обработку")
    result = gr.Textbox(label="Статус")

    button.click(
        fn=prepare_video,
        inputs=video,
        outputs=result
    )

app.launch()
