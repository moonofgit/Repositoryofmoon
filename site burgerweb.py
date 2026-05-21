from tkinter import *

janela = Tk()
janela.title("BurgerWeb")
janela.geometry("500x400")

topo = Frame(janela)
topo.pack(fill="x")

Label(topo, text="🍔 BurgerWeb", font=("Arial", 14, "bold")).pack(side="left")
Button(topo, text="Login").pack(side="right")

Label(
    janela,
    text="Atenção: Não estamos trabalhando com X-Ratão no momento e não adicionamos mais do que 3 tipos de queijo.",
    bg="yellow",
    fg="red",
    wraplength=450,
    font=("Arial", 10, "bold")
).pack(fill="x", pady=10)

ingredientes = Frame(janela)
ingredientes.pack(pady=20)

pao = StringVar()

Label(ingredientes, text="Escolha o pão:").pack()

Radiobutton(ingredientes, text="Australiano", variable=pao, value="Australiano").pack()
Radiobutton(ingredientes, text="Gergelim", variable=pao, value="Gergelim").pack()
Radiobutton(ingredientes, text="Brioche", variable=pao, value="Brioche").pack()

hamburguer = IntVar(value=1)
Checkbutton(
    ingredientes,
    text="Hambúrguer de 160g",
    variable=hamburguer
).pack()

Checkbutton(ingredientes, text="Queijo").pack()
Checkbutton(ingredientes, text="Bacon").pack()
Checkbutton(ingredientes, text="Alface").pack()

erro = Label(janela, text="", fg="white", bg="red", font=("Arial", 10, "bold"))

def finalizar():
    if pao.get() == "":
        erro.config(text="ERRO: Escolha um pão!")
        erro.pack(pady=10)
    else:
        erro.config(text="Pedido Finalizado!")

rodape = Frame(janela)
rodape.pack(side="bottom", fill="x", pady=20)

Label(rodape, text="Preço Total: R$ 30,00").pack(side="left")

Button(
    rodape,
    text="Finalizar Pedido",
    bg="green",
    fg="white",
    command=finalizar
).pack(side="right")

janela.mainloop()

