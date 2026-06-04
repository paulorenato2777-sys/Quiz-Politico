

from flask import Flask, render_template, request, redirect, session
from db_config import salvar_resultado
app = Flask(__name__)
app.secret_key = "chave_simples"

# pontos das alternativas
pontos = {
    "a": -4,
    "b": -2,
    "c": 2,
    "d": 4
}

# perguntas
# perguntas
perguntas = [
    {
        "texto": "Papel do Estado na Economia (Empresas e Infraestrutura)",
        "a": "O Estado deve ser dono de tudo (energia, bancos, fábricas) e proibir empresas privadas em setores estratégicos.",
        "b": "O Estado deve ser o sócio majoritário e controlar os preços, mas permitir que empresas privadas prestem serviços sob sua ordem.",
        "c": "O Estado deve apenas regular e fiscalizar, deixando que empresas privadas compitam entre si para oferecer o melhor serviço.",
        "d": "O Estado não deve ter nenhuma empresa e nem regular nada; o mercado livre se ajusta sozinho pela oferta e demanda."
    },
    {
        "texto": "Impostos e Distribuição de Renda",
        "a": "Confisco de grandes fortunas e imposto de quase 100% para quem ganha muito, para dar tudo ao Estado e dividir igualmente.",
        "b": "Imposto Progressivo: quem ganha mais paga uma fatia maior para sustentar saúde e educação pública de qualidade para todos.",
        "c": "Imposto Simples e Baixo: uma taxa pequena para todos, focada apenas em manter o básico (segurança/justiça), deixando o resto com o setor privado.",
        "d": "Imposto é roubo: o Estado não deve cobrar nada de ninguém, e cada cidadão paga pelos serviços que quiser contratar."
    },
    {
        "texto": "Leis Trabalhistas e Mercado de Trabalho",
        "a": "O trabalhador deve ter estabilidade total e o governo deve definir todos os salários e benefícios, impedindo demissões.",
        "b": "Deve haver uma lei forte (tipo CLT) que garanta direitos básicos (férias, 13º, FGTS) e proteja o elo mais fraco.",
        "c": "Flexibilização: a lei deve garantir o mínimo, mas patrão e empregado devem ter liberdade para negociar o que for melhor para ambos.",
        "d": "Sem leis trabalhistas: o trabalho é um contrato livre. Se o cara não gosta do salário, ele procura outro; o governo não se mete."
    },
    {
        "texto": "Abertura Comercial e Indústria",
        "a": "Fechamento total: proibição de importados para que o país consuma apenas o que é fabricado aqui, custe o que custar.",
        "b": "Protecionismo Moderado: taxar produtos de fora para proteger as fábricas nacionais até que elas consigam competir.",
        "c": "Livre Comércio: reduzir ao máximo os impostos de importação para que o povo compre produtos melhores e mais baratos de qualquer lugar do mundo.",
        "d": "Fronteiras Abertas: fim de qualquer barreira alfandegária ou controle de entrada de mercadorias; mercado global total."
    },
    {
        "texto": "Auxílios Sociais e Combate à Pobreza",
        "a": "O Estado deve prover tudo: casa, comida e renda básica para todos os cidadãos, independente de trabalharem ou não.",
        "b": "O governo deve ter programas de transferência de renda (como Bolsa Família) e serviços públicos gratuitos para reduzir a desigualdade.",
        "c": "Os auxílios devem ser mínimos e temporários, apenas para casos de extrema miséria, focando em incentivar a pessoa a achar um emprego rápido.",
        "d": "Não deve existir auxílio estatal: a ajuda aos pobres deve vir apenas de caridade particular, igrejas e ONGs, sem tirar dinheiro de quem produz."
    },
    {
        "texto": "Cotas Raciais e Sociais em Universidades e Concursos",
        "a": "O Estado deve garantir cotas amplas e permanentes para negros, indígenas e alunos de escola pública, como forma de reparação histórica obrigatória.",
        "b": "O Estado deve manter cotas sociais (por renda), priorizando quem é pobre independente da cor, para equilibrar as oportunidades de estudo.",
        "c": "O Estado não deve usar cotas, mas sim investir apenas na base (ensino fundamental) para que todos compitam de igual para igual no futuro.",
        "d": "Cotas de qualquer tipo são injustas: o critério deve ser 100% mérito e nota, sem qualquer interferência do governo nas seleções."
    },
    {
        "texto": "Liberdades Individuais e Costumes (Drogas, Aborto, Família)",
        "a": "O Estado deve proibir comportamentos que firam a moral coletiva ou a ideologia do governo, controlando o que o cidadão faz no privado.",
        "b": "O Estado deve garantir direitos individuais progressistas (como legalização de pautas sociais), atuando para proteger as minorias.",
        "c": "O Estado deve ser neutro: não deve incentivar nem proibir, deixando que a sociedade decida seus valores através da cultura e da religião.",
        "d": "Liberdade Individual Plena: O governo não tem direito de proibir nada que um adulto faz consensualmente; cada um manda na sua própria vida."
    }
]


# classificação
def classificar(total):
    if total <= -30:
        return "Extrema Esquerda"
    elif total <= -24:
        return "Extrema Esquerda → Esquerda"
    elif total <= -18:
        return "Esquerda"
    elif total <= -12:
        return "Esquerda → Centro-Esquerda"
    elif total <= -6:
        return "Centro-Esquerda"
    elif total <= -1:
        return "Centro-Esquerda → Centro"
    elif total == 0:
        return "Centro"
    elif total <= 5:
        return "Centro → Centro-Direita"
    elif total <= 11:
        return "Centro-Direita"
    elif total <= 17:
        return "Centro-Direita → Direita"
    elif total <= 23:
        return "Direita"
    elif total <= 29:
        return "Direita → Extrema Direita"
    else:
        return "Extrema Direita"


@app.route("/", methods=["GET", "POST"])
def quiz():
    if "indice" not in session:
        session["indice"] = 0
        session["total"] = 0

    if request.method == "POST":
        escolha = request.form["opcao"]
        session["total"] += pontos[escolha]
        session["indice"] += 1

        if session["indice"] >= len(perguntas):
            return redirect("/formulario")  # muda pra página do nome

    pergunta_atual = perguntas[session["indice"]]
    return render_template("quiz.html", pergunta=pergunta_atual)

# NOVA ROTA: formulário pra digitar o nome
@app.route("/formulario", methods=["GET", "POST"])
def formulario():
    if request.method == "POST":
        nome = request.form["nome"]
        session["nome_usuario"] = nome
        return redirect("/resultado")
    
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>Seu Nome</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; font-family: 'Segoe UI', sans-serif; }
            body { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; display: flex; justify-content: center; align-items: center; }
            .container { background: white; border-radius: 20px; padding: 50px; max-width: 500px; width: 100%; text-align: center; box-shadow: 0 20px 60px rgba(0,0,0,0.3); }
            h1 { color: #333; margin-bottom: 30px; }
            input { width: 100%; padding: 15px; font-size: 18px; border: 2px solid #ddd; border-radius: 10px; margin-bottom: 20px; }
            button { background: linear-gradient(90deg, #667eea, #764ba2); color: white; border: none; padding: 15px; font-size: 18px; border-radius: 10px; cursor: pointer; width: 100%; }
            button:hover { transform: translateY(-2px); }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🏛️ Digite seu nome</h1>
            <form method="post">
                <input type="text" name="nome" placeholder="Seu nome aqui..." required>
                <button type="submit">Ver Resultado</button>
            </form>
        </div>
    </body>
    </html>
    '''

@app.route("/resultado")
def resultado():
    total = session["total"]
    aspecto = classificar(total)
    nome = session.get("nome_usuario", "Anônimo")
    
    # salva no banco de dados
    salvar_resultado(nome, total, aspecto)
    
    session.clear()
    
    return render_template("resultado.html", total=total, aspecto=aspecto)

if __name__ == "__main__":
    app.run(debug=True)
