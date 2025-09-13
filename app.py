import dash
from dash import dcc, html, Input, Output, State, dash_table
from openpyxl import load_workbook
import pandas as pd
import base64
import docx
import fitz
import io
import os

UPLOADS_FOLDER = "./uploads"
UPLOADS_FILE = "./uploads/output.txt"
DOWNLOAD_FILE = "uploads/output.xlsx"

app = dash.Dash(__name__, suppress_callback_exceptions=True)
server = app.server
os.makedirs(UPLOADS_FOLDER, exist_ok=True)

left_div =  html.Div([
        html.H3("Job Description"),
        dcc.Textarea(
            id="job-description",
            placeholder="Enter job description...",
            style={"width": "100%", "height": 150}),
        html.Button("Save", id="save-button", n_clicks=0),  # Кнопка сохранения
        html.Div(id="output-text") 
    ], style={"width": "45%", "display": "inline-block", "verticalAlign": "top"})

right_div = html.Div([
        html.H3("Upload resumes"),
        dcc.Upload(
            id="upload-resumes",
            children=html.Button("Drag files here or click to select"),
            accept=".pdf,.doc,.docx,.txt",
            multiple=True,
            style={
            'width': '250px',  # Установите желаемую ширину
            'height': '22.5px',  # Установите желаемую высоту
            'fontSize': '16px',  # Увеличьте размер шрифта, если нужно
            'backgroundColor': '#4CAF50',  # Цвет фона кнопки
            'color': 'white',  # Цвет текста кнопки
            'border': 'none',  # Убираем рамку
            'borderRadius': '5px',  # Закругление углов            
            'textAlign': 'center'  # Выравнивание текста по центру
                }
        ),        
        html.Div(id="file-list")  # Вывод списка загруженных файлов
    ], style={"width": "45%", "display": "inline-block", "verticalAlign": "top", 'marginLeft': '4%'})

app.layout = html.Div([
    html.H1("Analysis of resumes and vacancies", style={"text-align": "center"}),
    html.Br(), 
    left_div,
    dcc.Store(id="job-description-store"),
    right_div,       
    html.Button("Download DataFrame", id="download-btn", style={"display": "none", 'margin-left': '65%'}
    ),
    dcc.Download(id="download-file")  # Компонент для скачивания    
])

def parse_contents(contents, filename, output_file):
    content_type, content_string = contents.split(',')
    decoded = base64.b64decode(content_string)

    try:
        if filename.lower().endswith('.pdf'):
            with fitz.open(stream=io.BytesIO(decoded), filetype="pdf") as doc:
                text = "\n".join([page.get_text("text") for page in doc])

        elif filename.lower().endswith('.docx'):
            doc = docx.Document(io.BytesIO(decoded))
            text = "\n".join([para.text for para in doc.paragraphs if para.text])

        elif filename.lower().endswith('.txt'):
            text = decoded.decode('utf-8')
        else:
            return html.Div(["Unsupported file format."])

        # Формируем датафрейм с данными (первые 20 строк)
        temp_text = text.split("\n")[:20]
        display_text = "\n".join(temp_text) + "..."        

    except Exception as e:
        print(f"Error processing file {filename}: {e}")
        return html.Div(["There was an error processing this file."])

    df = pd.DataFrame({
        "Наименование файла": [filename],
        "Содержание файла": [text]
    })

    if os.path.exists(output_file):
        # Открываем существующий файл Excel
        book = load_workbook(output_file)
        if 'Sheet1' in book.sheetnames:
            sheet = book['Sheet1']
        else:
            sheet = book.create_sheet('Sheet1')

        # Находим номер строки, с которой начнем запись
        startrow = sheet.max_row  # Получаем максимальный номер строки
        for r_idx, row in df.iterrows():
            for c_idx, value in enumerate(row):
                sheet.cell(row=startrow + r_idx + 1, column=c_idx + 1, value=value)
        # Сохраняем изменения
        book.save(output_file)
    else:
        # Создаем новый Excel файл, если он не существует
        df.to_excel(output_file, index=False)


    return html.Div([
        html.H5(filename),                  
        html.Div('Raw Content:'),        
        html.P(display_text, style={'whiteSpace': 'pre-wrap', 'wordBreak': 'break-all'})
    ])

#Сохранения текста "Job Description"
@app.callback(
        Output("output-text", "children"), 
        Input("save-button", "n_clicks"),
        State("job-description", "value")
)
def update_job_description(n_clicks, value):
    if n_clicks > 0 and value:
        with open(UPLOADS_FILE, "w", encoding="utf-8") as f:
            f.write(value)
            return "Text saved successfully"
        
    else:
        return "There is nothing yet"
    
#Выводим список загруженных файлов и делаем видимую кнопку для скачивания
@app.callback(
    [Output("file-list", "children"), Output("download-btn", "style")],
    Input("upload-resumes", "contents"),
    State("upload-resumes", "filename"),
    
)
def update_file_list(contents, filenames):
    if not contents:
        return "No files uploaded yet.", {"display": "none"}
    file_divs = []
    for content, filename, in zip(contents, filenames):
        file_divs.append(parse_contents(content, filename, "uploads/output.xlsx"))

    return file_divs, {"display": "block", 'margin-left': '65%'}

#Cкачиваем датафрейм с резюме
@app.callback(
    Output("download-file", "data"),
    Input("download-btn", "n_clicks"),
    prevent_initial_call=True,
)
def download_file(n_clicks):
    return dcc.send_file(DOWNLOAD_FILE)

if __name__ == '__main__':
    app.run_server(debug=True)
