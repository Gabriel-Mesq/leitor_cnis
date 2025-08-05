import fitz
import re
import csv
import os
from collections import defaultdict

VINCULOS_PADRAO = [
    "SECRETARIA DE ESTADO DA ADMINISTRACAO",
    # Adicione outros vínculos aqui conforme necessário
]

def ler_ou_criar_vinculos_txt():
    caminho = os.path.join(os.path.dirname(__file__), "vinculos.txt")
    if not os.path.exists(caminho):
        with open(caminho, "w", encoding="utf-8") as f:
            for vinculo in VINCULOS_PADRAO:
                f.write(vinculo + "\n")
    with open(caminho, encoding="utf-8") as f:
        return [linha.strip() for linha in f if linha.strip()]

def extrair_remuneracao(pdf_path, csv_path):
    vinculos_validos = ler_ou_criar_vinculos_txt()

    doc = fitz.open(pdf_path)
    paginas_alvo = {}
    for num in range(len(doc)):
        texto = doc[num].get_text()
        for vinculo in vinculos_validos:
            if vinculo in texto:
                paginas_alvo[num] = texto
                break

    regex_remuneracao = re.compile(r'(\d{2}/\d{4})\s+([\d\.]+,\d{2})')
    dados_organizados = defaultdict(lambda: defaultdict(lambda: {
        'Jan': 0, 'Fev': 0, 'Mar': 0, 'Abr': 0, 'Mai': 0, 'Jun': 0,
        'Jul': 0, 'Ago': 0, 'Set': 0, 'Out': 0, 'Nov': 0, 'Dez': 0
    }))
    meses = {
        '01': 'Jan', '02': 'Fev', '03': 'Mar', '04': 'Abr', '05': 'Mai', '06': 'Jun',
        '07': 'Jul', '08': 'Ago', '09': 'Set', '10': 'Out', '11': 'Nov', '12': 'Dez'
    }

    for num_pagina, conteudo in paginas_alvo.items():
        matricula = None
        for vinculo in vinculos_validos:
            if vinculo in conteudo:
                matricula = vinculo
                break
        if matricula:
            matches = regex_remuneracao.findall(conteudo)
            for competencia, valor in matches:
                mes, ano = competencia.split('/')
                valor_float = float(valor.replace('.', '').replace(',', '.'))
                if mes in meses:
                    dados_organizados[matricula][ano][meses[mes]] = valor_float

    dados_csv = []
    for matricula, anos in dados_organizados.items():
        for ano, meses_valores in anos.items():
            linha = [matricula, ano]
            linha.extend([
                meses_valores['Jan'], meses_valores['Fev'], meses_valores['Mar'],
                meses_valores['Abr'], meses_valores['Mai'], meses_valores['Jun'],
                meses_valores['Jul'], meses_valores['Ago'], meses_valores['Set'],
                meses_valores['Out'], meses_valores['Nov'], meses_valores['Dez']
            ])
            dados_csv.append(linha)

    cabecalhos = [
        "Matrícula", "Ano", "Jan Valor (R$)", "Fev Valor (R$)", "Mar Valor (R$)",
        "Abr Valor (R$)", "Mai Valor (R$)", "Jun Valor (R$)", "Jul Valor (R$)",
        "Ago Valor (R$)", "Set Valor (R$)", "Out Valor (R$)", "Nov Valor (R$)", "Dez Valor (R$)"
    ]

    with open(csv_path, "w", newline='', encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(cabecalhos)
        writer.writerows(dados_csv)

    return len(dados_csv)