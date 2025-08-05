import tkinter as tk
from tkinter import filedialog, messagebox
from extrator import extrair_remuneracao

def iniciar_interface():
    def selecionar_pdf():
        caminho_pdf = filedialog.askopenfilename(
            title="Selecione o arquivo PDF",
            filetypes=[("PDF files", "*.pdf")]
        )
        if caminho_pdf:
            entrada_pdf.delete(0, tk.END)
            entrada_pdf.insert(0, caminho_pdf)

    def selecionar_csv():
        caminho_csv = filedialog.asksaveasfilename(
            title="Salvar como",
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")]
        )
        if caminho_csv:
            entrada_csv.delete(0, tk.END)
            entrada_csv.insert(0, caminho_csv)

    def mostrar_ajuda():
        messagebox.showinfo(
            "Ajuda",
            "1. Clique em 'Selecionar...' para escolher o arquivo PDF do CNIS.\n"
            "2. Clique em 'Selecionar...' para escolher onde salvar o arquivo CSV.\n"
            "3. Clique em 'Executar Extração' para gerar o CSV.\n"
            "4. Você verá uma mensagem ao finalizar.\n\n"
            "Dúvidas? Procure o suporte técnico."
        )

    def executar():
        pdf = entrada_pdf.get()
        csv_ = entrada_csv.get()
        if not pdf or not csv_:
            status_var.set("Selecione o PDF e o local para salvar o CSV.")
            messagebox.showerror("Erro", "Selecione o PDF e o local para salvar o CSV.")
            return
        try:
            status_var.set("Processando, aguarde...")
            root.update_idletasks()
            total = extrair_remuneracao(pdf, csv_)
            status_var.set(f"Concluído! {total} registros salvos.")
            messagebox.showinfo("Sucesso", f"Extração concluída. {total} registros salvos em '{csv_}'.")
        except Exception as e:
            status_var.set("Erro ao processar.")
            messagebox.showerror("Erro", str(e))

    root = tk.Tk()
    root.title("Leitor CNIS - Extração de Remuneração v0.1")
    root.configure(bg="#f0f4f8")

    # Título e descrição
    tk.Label(root, text="Leitor CNIS", font=("Arial", 18, "bold"), bg="#f0f4f8").grid(row=0, column=0, columnspan=3, pady=(15, 0))
    tk.Label(root, text="Extraia remunerações do PDF do CNIS para CSV de forma simples.", font=("Arial", 11), bg="#f0f4f8").grid(row=1, column=0, columnspan=3, pady=(0, 5))
    tk.Label(root, text="Versão 0.1", font=("Arial", 9, "italic"), fg="gray", bg="#f0f4f8").grid(row=2, column=0, columnspan=3, pady=(0, 15))

    # PDF
    tk.Label(root, text="Arquivo PDF:", bg="#f0f4f8").grid(row=3, column=0, sticky="e", padx=5, pady=5)
    entrada_pdf = tk.Entry(root, width=50)
    entrada_pdf.grid(row=3, column=1, padx=5, pady=5)
    tk.Button(root, text="Selecionar...", command=selecionar_pdf, bg="#e1eafc").grid(row=3, column=2, padx=5, pady=5)

    # CSV
    tk.Label(root, text="Salvar CSV em:", bg="#f0f4f8").grid(row=4, column=0, sticky="e", padx=5, pady=5)
    entrada_csv = tk.Entry(root, width=50)
    entrada_csv.grid(row=4, column=1, padx=5, pady=5)
    tk.Button(root, text="Selecionar...", command=selecionar_csv, bg="#e1eafc").grid(row=4, column=2, padx=5, pady=5)

    # Botões
    tk.Button(root, text="Executar Extração", command=executar, width=20, bg="#b6e0a7").grid(row=5, column=1, pady=15)
    tk.Button(root, text="Ajuda", command=mostrar_ajuda, width=10, bg="#ffe599").grid(row=5, column=2, pady=15)

    # Status
    status_var = tk.StringVar()
    status_var.set("Pronto.")
    tk.Label(root, textvariable=status_var, fg="gray", bg="#f0f4f8").grid(row=6, column=0, columnspan=3, pady=(0, 10))

    root.resizable(False, False)
    root.mainloop()