#!/usr/bin/env python3
from flask import Flask, send_file, render_template_string
import os

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

@app.route('/')
def index():
    """Redirige a la página principal"""
    with open(os.path.join(BASE_DIR, 'index.html'), 'r', encoding='utf-8') as f:
        return f.read()

@app.route('/download.html')
def download_page():
    """Página de descargas"""
    with open(os.path.join(BASE_DIR, 'download.html'), 'r', encoding='utf-8') as f:
        return f.read()

@app.route('/download/pptx')
def download_pptx():
    """Descarga el archivo PPTX con headers correctos"""
    pptx_path = os.path.join(BASE_DIR, 'Diseño_Organizacional.pptx')
    
    if not os.path.exists(pptx_path):
        return f"❌ Archivo no encontrado: {pptx_path}", 404
    
    return send_file(
        pptx_path,
        as_attachment=True,
        download_name='Diseño_Organizacional.pptx',
        mimetype='application/vnd.openxmlformats-officedocument.presentationml.presentation'
    )

@app.route('/Diseño_Organizacional.pptx')
def download_pptx_direct():
    """Ruta alternativa para descargar PPTX directamente"""
    pptx_path = os.path.join(BASE_DIR, 'Diseño_Organizacional.pptx')
    
    if not os.path.exists(pptx_path):
        return f"❌ Archivo no encontrado: {pptx_path}", 404
    
    return send_file(
        pptx_path,
        as_attachment=True,
        download_name='Diseño_Organizacional.pptx',
        mimetype='application/vnd.openxmlformats-officedocument.presentationml.presentation'
    )

@app.route('/index.html')
def index_html():
    """Página principal completa"""
    with open(os.path.join(BASE_DIR, 'index.html'), 'r', encoding='utf-8') as f:
        return f.read()

if __name__ == '__main__':
    print("🚀 Servidor Flask iniciando en http://localhost:8080")
    print("📥 Descarga PPTX: http://localhost:8080/download.html")
    print("🌐 Página principal: http://localhost:8080/")
    app.run(host='0.0.0.0', port=8080, debug=False)
