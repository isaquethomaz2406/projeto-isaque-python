from tkinter import *

# cores
cor1 = "#34eb64"
cor2 = "#eb3434" # Vermelho para os botões de função
cor3 = "#343aeb"
cor4 = "#e8eb34"
cor5 = "#00010a"
cor6 = "#a200ff"
cor7 = "#fefcff"

janela = Tk()
janela.title("calculadora")
janela.geometry("235x318")
janela.config(bg=cor7)

# Variável para armazenar os valores digitados
todos_valores = ""

# Funções da lógica da calculadora
def entrar_valores(event):
    global todos_valores
    todos_valores = todos_valores + str(event)
    valor_texto.set(todos_valores)

def colocar_parenteses():
    global todos_valores
    # Conta quantos '(' e ')' existem na tela
    abertos = todos_valores.count('(')
    fechados = todos_valores.count(')')
    
    # Se não houver texto, ou o último caractere for um operador, abre parênteses
    if todos_valores == "" or todos_valores[-1] in "+-*/(":
        todos_valores += "("
    # Se houver parênteses abertos sem fechar, fecha parênteses
    elif abertos > fechados:
        todos_valores += ")"
    # Caso contrário, abre um novo parêntese
    else:
        todos_valores += "("
        
    valor_texto.set(todos_valores)

def calcular():
    global todos_valores
    try:
        resultado = eval(todos_valores)
        valor_texto.set(str(resultado))
        todos_valores = str(resultado)
    except Exception:
        valor_texto.set("Erro")
        todos_valores = ""

def limpar_tela():
    global todos_valores
    todos_valores = ""
    valor_texto.set("")

def apagar_ultimo():
    global todos_valores
    todos_valores = todos_valores[:-1]
    valor_texto.set(todos_valores)

# frame amarelo no topo (cabeçalho)
frame_tela = Frame(janela, width=235, height=60, bg=cor7)
frame_tela.grid(row=0, column=0)

# frame azul para os botões
frame_botoes = Frame(janela, width=235, height=258, bg=cor7)
frame_botoes.grid(row=1, column=0)

# visor
valor_texto = StringVar()
app_Label = Label(
    frame_tela, textvariable=valor_texto, width=16, height=2, padx=7, relief=FLAT, 
    anchor="e", justify=RIGHT, font=('Ivy 18'), bg=cor5, fg=cor7
)
app_Label.place(x=0, y=0)

# botão de divisão
b_dividir = Button(
    frame_botoes, text="/", width=5, height=2, bg=cor2, font=('Ivy 13 bold'), 
    relief=RAISED, overrelief=RIDGE, command=lambda: entrar_valores('/')
)
b_dividir.place(x=177, y=0)

# botão C
b_1 = Button(
    frame_botoes, text="C", width=5, height=2, bg=cor7, font=('Ivy 13 bold'), 
    relief=RAISED, overrelief=RIDGE, command=limpar_tela
)
b_1.place(x=0, y=0)

# botão apagar
b_2 = Button(
    frame_botoes, text="⌫", width=5, height=2, bg=cor7, font=('Ivy 13 bold'), 
    relief=RAISED, overrelief=RIDGE, command=apagar_ultimo
)
b_2.place(x=59, y=0)

# botão parênteses (Modificado para chamar a nova função)
b_3 = Button(
    frame_botoes, text="()", width=5, height=2, bg=cor7, font=('Ivy 13 bold'), 
    relief=RAISED, overrelief=RIDGE, command=colocar_parenteses
)
b_3.place(x=118, y=0)

# 7
b_4 = Button(
    frame_botoes, text="7", width=5, height=2, bg=cor7, font=('Ivy 13 bold'), 
    relief=RAISED, overrelief=RIDGE, command=lambda: entrar_valores('7')
)
b_4.place(x=0, y=52)

# 8
b_5 = Button(
    frame_botoes, text="8", width=5, height=2, bg=cor7, font=('Ivy 13 bold'), 
    relief=RAISED, overrelief=RIDGE, command=lambda: entrar_valores('8')
)
b_5.place(x=59, y=52)

# 9
b_6 = Button(
    frame_botoes, text="9", width=5, height=2, bg=cor7, font=('Ivy 13 bold'), 
    relief=RAISED, overrelief=RIDGE, command=lambda: entrar_valores('9')
)
b_6.place(x=118, y=52)

# multiplicação
b_7 = Button(
    frame_botoes, text="*", width=5, height=2, bg=cor2, font=('Ivy 13 bold'), 
    relief=RAISED, overrelief=RIDGE, command=lambda: entrar_valores('*')
)
b_7.place(x=177, y=52)

# 4
b_8 = Button(
    frame_botoes, text="4", width=5, height=2, bg=cor7, font=('Ivy 13 bold'), 
    relief=RAISED, overrelief=RIDGE, command=lambda: entrar_valores('4')
)
b_8.place(x=0, y=104)

# 5
b_9 = Button(
    frame_botoes, text="5", width=5, height=2, bg=cor7, font=('Ivy 13 bold'), 
    relief=RAISED, overrelief=RIDGE, command=lambda: entrar_valores('5')
)
b_9.place(x=59, y=104)

# 6
b_10 = Button(
    frame_botoes, text="6", width=5, height=2, bg=cor7, font=('Ivy 13 bold'), 
    relief=RAISED, overrelief=RIDGE, command=lambda: entrar_valores('6')
)
b_10.place(x=118, y=104)

# subtração
b_11 = Button(
    frame_botoes, text="-", width=5, height=2, bg=cor2, font=('Ivy 13 bold'), 
    relief=RAISED, overrelief=RIDGE, command=lambda: entrar_valores('-')
)
b_11.place(x=177, y=104)

# 1
b_12 = Button(
    frame_botoes, text="1", width=5, height=2, bg=cor7, font=('Ivy 13 bold'), 
    relief=RAISED, overrelief=RIDGE, command=lambda: entrar_valores('1')
)
b_12.place(x=0, y=156)

# 2
b_13 = Button(
    frame_botoes, text="2", width=5, height=2, bg=cor7, font=('Ivy 13 bold'), 
    relief=RAISED, overrelief=RIDGE, command=lambda: entrar_valores('2')
)
b_13.place(x=59, y=156)

# 3
b_14 = Button(
    frame_botoes, text="3", width=5, height=2, bg=cor7, font=('Ivy 13 bold'), 
    relief=RAISED, overrelief=RIDGE, command=lambda: entrar_valores('3')
)
b_14.place(x=118, y=156)

# soma
b_15 = Button(
    frame_botoes, text="+", width=5, height=2, bg=cor2, font=('Ivy 13 bold'), 
    relief=RAISED, overrelief=RIDGE, command=lambda: entrar_valores('+')
)
b_15.place(x=177, y=156)

# 0
b_16 = Button(
    frame_botoes, text="0", width=11, height=2, bg=cor7, font=('Ivy 13 bold'), 
    relief=RAISED, overrelief=RIDGE, command=lambda: entrar_valores('0')
)
b_16.place(x=0, y=208)

# ponto
b_17 = Button(
    frame_botoes, text=".", width=5, height=2, bg=cor7, font=('Ivy 13 bold'), 
    relief=RAISED, overrelief=RIDGE, command=lambda: entrar_valores('.')
)
b_17.place(x=118, y=208)

# igual
b_18 = Button(
    frame_botoes, text="=", width=5, height=2, bg=cor2, font=('Ivy 13 bold'), 
    relief=RAISED, overrelief=RIDGE, command=calcular
)
b_18.place(x=177, y=208)

janela.mainloop()
