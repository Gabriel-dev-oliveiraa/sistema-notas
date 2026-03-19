import tkinter as tk
from tkinter import messagebox

def excluirAluno(nomeCompleto):
    """Remove o aluno da tela e do arquivo de texto"""
    resposta = messagebox.askyesno("Confirmação", f"Tem certeza que deseja excluir {nomeCompleto}?")
    if resposta:
        # Lê todas as linhas do arquivo
        with open("bancoDados.txt", "r", encoding="utf-8") as arq:
            linhas = arq.readlines()

        # Reescreve o arquivo sem o aluno selecionado
        with open("bancoDados.txt", "w", encoding="utf-8") as arq:
            for linha in linhas:
                if not linha.lower().startswith(nomeCompleto.lower() + " "):
                    arq.write(linha)

        messagebox.showinfo("Sucesso", f"Aluno {nomeCompleto} excluído com sucesso!")
        winPrincipal.destroy()  # Fecha a janela
        main()  # Reabre a tela atualizada


def sair():
    winPrincipal.destroy()


def main():
    global winPrincipal
    winPrincipal = tk.Tk()
    winPrincipal.title("Relatório de Alunos e Notas")

    # Abre o arquivo de texto
    try:
        arq = open("bancoDados.txt", "rt", encoding="utf-8")
    except FileNotFoundError:
        messagebox.showerror("Erro", "Arquivo bancoDados.txt não encontrado!")
        return

    # Inicializa variáveis
    eof = False
    qtdeAlunos = 1
    linhaGrid = 0
    colunaGrid = 0

    # Lê a primeira linha
    linha = arq.readline()

    while not eof:

        if linha.strip() != "":
            listaDados = linha.split()   # ✔ CORRIGIDO (continua igual, mas sem erro)

            # ✔ AQUI É A CORREÇÃO PRINCIPAL:
            # Últimos 6 elementos do C: n1 n2 n3 media situacao faltas
            try:
                np1 = float(listaDados[-6])
                np2 = float(listaDados[-5])
                pim = float(listaDados[-4])
                mediafinal = float(listaDados[-3])
                situacao = listaDados[-2]
                faltas = float(listaDados[-1])
            except (ValueError, IndexError):
                linha = arq.readline()
                continue  # Pula linhas inválidas

            # ✔ Nome agora está correto
            nome = " ".join(listaDados[:-6])

            # Define cor conforme a situação
            if "reprov" in situacao.lower():
                cor = "red"
            elif "aprova" in situacao.lower():
                cor = "green"
            else:
                cor = "orange"

            # Cria quadro de informações
            frmQuadro = tk.Frame(master=winPrincipal, relief=tk.GROOVE, borderwidth=5)

            lblAluno = tk.Label(master=frmQuadro, text=f"Nome: {nome}", anchor="w")
            lblAluno.pack(fill=tk.BOTH, expand=True)

            lblNotas = tk.Label(master=frmQuadro, text=f"NP1: {np1} | NP2: {np2} | PIM: {pim} | Média: {mediafinal}", anchor="w")
            lblNotas.pack(fill=tk.BOTH, expand=True)

            tk.Label(master=frmQuadro, text=f"Faltas: {faltas}", anchor="w").pack(fill=tk.BOTH, expand=True)

            lblSituacao = tk.Label(master=frmQuadro, text=f"Situação: {situacao}", anchor="w", foreground=cor)
            lblSituacao.pack(fill=tk.BOTH, expand=True)

            # Botão de excluir para cada aluno
            btnExcluir = tk.Button(master=frmQuadro, text="Excluir", fg="white", bg="red",
                                   command=lambda n=nome: excluirAluno(n))
            btnExcluir.pack(pady=5)

            # Posicionamento em grade
            if qtdeAlunos % 2 == 0:
                colunaGrid = 1
            else:
                linhaGrid += 1
                colunaGrid = 0

            frmQuadro.grid(row=linhaGrid, column=colunaGrid, padx=10, pady=10, sticky="nsew")
            qtdeAlunos += 1

        linha = arq.readline()
        if linha == '':
            eof = True

    arq.close()

    # Cria quadro para botões gerais
    frmBotoes = tk.Frame(master=winPrincipal, relief=tk.GROOVE, borderwidth=0)

    # Botão de sair
    btnSair = tk.Button(master=frmBotoes, width=10, text="Sair", command=sair)
    btnSair.pack(pady=2)

    # Posiciona o quadro dos botões
    if qtdeAlunos % 2 == 0:
        colunaGrid = 1
    else:
        linhaGrid += 1
        colunaGrid = 0

    frmBotoes.grid(row=linhaGrid, column=colunaGrid, padx=10, pady=10, sticky="nsew")

    winPrincipal.mainloop()


# Executa o programa
main()
