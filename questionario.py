import textwrap
import csv
import os
from datetime import datetime

# ==========================================
# 1. DADOS DO QUESTIONÁRIO (METADADOS)
# ==========================================

# Os esquemas seguem um padrão matemático de repetição a cada 18 perguntas
ESQUEMAS = [
    "Privação Emocional", "Abandono", "Desconfiança/Abuso", 
    "Isolamento Social/Alienação", "Defectividade/Vergonha", "Fracasso", 
    "Dependência/Incompetência", "Vulnerabilidade ao dano/doença", "Emaranhamento", 
    "Subjugação", "Autossacrifício", "Inibição Emocional", 
    "Padrões Inflexíveis", "Arrogo/Grandiosidade", "Autocontrole Insuficiente", 
    "Busca de Aprovação/Reconhecimento", "Negatividade/Pessimismo", "Postura Punitiva"
]

PERGUNTAS = [
    "Eu não tive ninguém para me dar afeto, cuidado e proteção, que partilhasse sua vida comigo, ou que se importasse de verdade com as coisas que me acontecem.",
    "Eu percebo que me agarro às pessoas que são próximas de mim com medo de que elas me abandonem.",
    "Eu sinto que as pessoas vão tirar vantagem de mim.",
    "Eu não me encaixo.",
    "Nenhum homem/mulher que eu deseje seria capaz de me amar depois de ver meus defeitos ou falhas.",
    "Quase nada do que eu faço no trabalho (ou nos estudos) é tão bom quanto o que os outros são capazes de fazer.",
    "Eu não me sinto capaz de me virar sem a ajuda dos outros no dia a dia.",
    "Parece que eu não consigo parar de sentir que algo ruim está prestes a acontecer.",
    "Eu ainda não consegui me separar dos meus pais (ambos ou um deles) do jeito que as outras pessoas da minha idade parecem ter se separado.",
    "Eu sinto que, se eu fizer o que quero, os outros não me apoiarão e poderão ficar bravos ou chateados comigo.",
    "Geralmente sou eu quem acaba cuidando das pessoas que são próximas de mim.",
    "Eu sou envergonhado demais para demonstrar sentimentos positivos para os outros (por ex.: afeto; demonstrar que me importo com eles).",
    "Eu tenho que ser o melhor na maioria das coisas que eu faço; não consigo aceitar o segundo lugar.",
    "Eu tenho muita dificuldade de aceitar um “não” quando quero algo dos outros.",
    "Parece que eu não consigo me disciplinar para concluir a maioria das tarefas rotineiras ou entediantes.",
    "Ter dinheiro e conhecer pessoas importantes faz com que eu me sinta uma pessoa com valor.",
    "Mesmo quando as coisas parecem estar indo bem, eu sinto que é apenas questão de tempo para que elas comecem a dar errado.",
    "Se eu cometer algum erro, mereço ser punido.",
    "Eu não tenho quem me dê carinho, apoio e afeto.",
    "Eu preciso tanto das pessoas que fico muito preocupado com a possibilidade de perdê-las.",
    "Eu sinto que não posso baixar a guarda na presença de outras pessoas, senão elas irão me machucar de propósito.",
    "Eu sou fundamentalmente diferente das outras pessoas.",
    "Ninguém que eu deseje iria querer ficar perto de mim se conhecesse quem eu sou de verdade.",
    "Eu sou incompetente quando se refere a realizações pessoais/profissionais.",
    "Eu me vejo como uma pessoa dependente dos outros no que se refere ao meu funcionamento diário.",
    "Eu sinto que uma tragédia (natural, financeira, criminal ou de saúde) pode acontecer a qualquer momento.",
    "Eu e meu pai/mãe temos a tendência de nos envolver demais nos problemas e na vida uns dos outros.",
    "Eu sinto como se eu não tivesse outra opção a não ser ceder aos desejos dos outros, senão eles irão ficar bravos, me rejeitar ou retaliar de alguma forma.",
    "Sou uma boa pessoa por pensar mais nos outros do que em mim.",
    "Eu acho constrangedor demonstrar o que eu sinto para as outras pessoas.",
    "Eu tento fazer o meu melhor; eu não consigo me conformar em ser “bom o suficiente”.",
    "Eu sou diferenciado e não deveria ter que aceitar muitas das restrições ou limitações impostas às outras pessoas.",
    "Se não consigo atingir um objetivo, eu logo me frustro e desisto.",
    "Minhas conquistas têm mais valor para mim se forem notadas pelas outras pessoas.",
    "Se algo de bom acontece, fico preocupado e pensando que algo ruim provavelmente vai acontecer depois.",
    "Se eu não der o meu melhor, eu tenho que me dar mal mesmo.",
    "Eu nunca me senti especial para ninguém.",
    "Eu me preocupo muito com a possibilidade de que pessoas próximas a mim me deixem ou me abandonem.",
    "É só uma questão de tempo até alguém me trair.",
    "Eu não faço parte: sou uma pessoa solitária.",
    "Eu não sou digno de receber amor, atenção e o respeito dos outros.",
    "A maioria das pessoas é mais capaz do que eu no trabalho e nas realizações pessoais.",
    "Me falta bom senso.",
    "Eu me preocupo muito em ser agredido fisicamente por alguém.",
    "Eu e meu pai/mãe temos dificuldades de deixar de contar detalhes íntimos uns para os outros sem nos sentirmos culpados.",
    "Nos relacionamentos, eu geralmente deixo que a outra pessoa tome as decisões e esteja no controle.",
    "Eu passo tanto tempo fazendo coisas para as pessoas com quem me importo que acabo tendo pouco tempo para mim mesmo.",
    "Eu acho difícil me sentir livre e ser espontâneo perto de outras pessoas.",
    "Eu tenho que dar conta de todas as minhas responsabilidades.",
    "Eu detesto me sentir obrigado a fazer algo ou que me impeçam de fazer aquilo que eu quero.",
    "Para mim, é muito difícil abrir mão de prazeres imediatos para atingir objetivos de longo prazo.",
    "Se as pessoas não me dão muita atenção, eu me sinto menos importante.",
    "Todo cuidado é pouco, quase sempre algo vai dar errado.",
    "Se eu não fizer minhas tarefas de forma correta, devo sofrer as consequências.",
    "Eu não tive ninguém que realmente me escutasse, compreendesse, ou estivesse conectado com as minhas verdadeiras necessidades e sentimentos.",
    "Quando alguém importante para mim parece estar se fechando ou se afastando, eu fico desesperado.",
    "Eu desconfio bastante das intenções das outras pessoas.",
    "Eu me sinto isolado ou desconectado dos outros.",
    "Eu sinto que sou alguém que não pode ser amado.",
    "Eu não sou tão talentoso no trabalho quanto a maioria das pessoas.",
    "Não se pode contar com meu julgamento em situações do dia a dia.",
    "Eu tenho medo de perder todo o meu dinheiro, de passar necessidades ou ficar muito pobre.",
    "Eu frequentemente sinto como se meus pais vivessem a minha vida ou vivessem através de mim – é como se eu não tivesse uma vida própria.",
    "Eu sempre deixei as outras pessoas escolherem por mim, então nem sei o que eu quero para mim mesmo.",
    "Eu sempre fui aquele que escuta os problemas de todo mundo.",
    "Eu me controlo tanto que muitas pessoas acham que eu não tenho emoções ou sou insensível.",
    "Sinto que há uma pressão constante para que eu conquiste e termine as coisas.",
    "Eu sinto que não deveria ter que seguir as regras e normas que as outras pessoas têm que seguir.",
    "Eu não consigo me forçar a fazer coisas que eu não goste, mesmo quando sei que é para o meu próprio bem.",
    "Quando eu faço comentários em uma reunião, ou sou apresentado a alguém em uma situação social, para mim é importante receber reconhecimento e admiração.",
    "Independentemente de quanto eu trabalhe, preocupo-me com a ideia de ter problemas financeiros sérios e perder quase tudo que tenho.",
    "Não importa os motivos que me levaram a cometer um erro. Quando faço algo errado, devo sofrer as consequências.",
    "Eu não tenho tido uma pessoa forte ou sábia para me dar conselhos úteis ou orientação quando não tenho certeza do que fazer.",
    "Às vezes eu me preocupo tanto que as pessoas possam me abandonar que as afasto de mim.",
    "Eu geralmente estou atento aos motivos ocultos e às segundas intenções das outras pessoas.",
    "Eu sempre me sinto deslocado ou de fora dos grupos.",
    "Sou inaceitável demais para mostrar para as pessoas como eu sou ou deixar que elas me conheçam bem.",
    "Não sou tão inteligente no trabalho (ou estudos) quanto a maioria das pessoas.",
    "Não tenho confiança na minha habilidade de resolver os problemas que surgem no dia a dia.",
    "Eu me preocupo com a possibilidade de desenvolver uma doença grave, mesmo que nada sério tenha sido diagnosticado por um médico.",
    "Eu muitas vezes sinto que não tenho uma identidade separada da do meu pai/mãe ou companheiro(a).",
    "Para mim, é muito difícil exigir que meus direitos sejam respeitados e que meus sentimentos sejam levados em consideração.",
    "As pessoas consideram que faço demais pelos outros e não faço o suficiente por mim mesmo.",
    "As pessoas me veem como alguém mais fechado emocionalmente.",
    "Eu não posso “pegar leve” comigo mesmo ou ficar arranjando desculpas pelos meus erros.",
    "Eu sinto que o que tenho a oferecer tem muito mais valor quando comparado ao que os outros têm para dar.",
    "Eu raramente consigo seguir com minhas resoluções ou projetos pessoais/profissionais.",
    "Receber muitos elogios dos outros faz com que eu me sinta uma pessoa de valor.",
    "Eu me preocupo que uma decisão errada possa causar um desastre.",
    "Sou uma pessoa má e que merece ser punida."
]

# Códigos ANSI para cor verde
verde = "\033[92m"
reset = "\033[0m"

# ==========================================
# 2. FUNÇÕES DO PIPELINE
# ==========================================

def exibir_instrucoes():
    """Exibe o cabeçalho e as instruções do questionário."""
    print("=" * 120)
    print(f"{verde}QUESTIONÁRIO DE ESQUEMAS DE YOUNG (YSQ){reset}".center(130))
    print("=" * 120)
    texto = ("Abaixo há uma lista de afirmações que as pessoas podem utilizar para descrever a si mesmas. Por favor, leia cada "
             "afirmação e então a classifique, baseando-se em quão bem ela descreve você ao longo do último ano. Quando você "
             "não tiver certeza, baseie sua resposta nos seus sentimentos, e não no que você acredita racionalmente que é verdade. "
             "Alguns dos itens se referem a sua relação com seus pais ou parceiro(s) amoroso(s). Se qualquer um deles já tiver falecido, "
             "por favor, responda a esses itens baseando-se na sua relação com eles enquanto eram vivos ou na sua relação com a pessoa "
             "que fez esse papel. Se você atualmente não tem um(a) parceiro(a) amoroso(a), mas teve parceiros(as) no passado, responda "
             "ao item baseando-se no parceiro(a) mais significativo que você teve recentemente.")
    
    print(textwrap.fill(texto, width=120))
    print("=" * 120)
    print("1 - Completamente falso sobre mim")
    print("2 - Em grande parte falso sobre mim")
    print("3 - Um pouco mais verdadeiro do que falso sobre mim")
    print("4 - Moderadamente verdadeiro sobre mim")
    print("5 - Em grande parte verdadeiro sobre mim")
    print("6 - Me descreve perfeitamente")
    print("=" * 120 + "\n")

def entrada_valida(numero_pergunta: int, texto_pergunta: str) -> int:
    """Valida se a entrada do usuário é um número inteiro entre 1 e 6."""
    while True:
        try:
            resposta = int(input(f"{verde}{numero_pergunta} - {texto_pergunta}{reset}\nResposta (1 a 6): "))
            if 1 <= resposta <= 6:
                return resposta
            else:
                print("⚠️  Digite um número entre 1 e 6.")
        except ValueError:
            print("⚠️  Entrada inválida. Use apenas números de 1 a 6.")

def salvar_csv(nome: str, medias: dict):
    """Realiza a persistência dos dados (Load) em formato estruturado (CSV)."""
    nome_arquivo = "resultados_ysq.csv"
    arquivo_existe = os.path.isfile(nome_arquivo)
    
    data_hora_atual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Prepara a linha de dados: Data, Nome, e os 18 valores de média
    linha_dados = [data_hora_atual, nome] + [round(medias[esq], 2) for esq in ESQUEMAS]
    cabecalho = ["Data_Hora", "Nome"] + ESQUEMAS
    
    with open(nome_arquivo, mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file, delimiter=';')
        
        # Escreve o cabeçalho apenas se o arquivo for novo
        if not arquivo_existe:
            writer.writerow(cabecalho)
        
        writer.writerow(linha_dados)
    
    print(f"\n{verde}✅ Dados salvos com sucesso no arquivo '{nome_arquivo}'.{reset}")

# ==========================================
# 3. ROTINA PRINCIPAL (MAIN)
# ==========================================

def main():
    print("")
    nome = input("Informe seu nome: ")
    print("")
    
    exibir_instrucoes()
    
    respostas = []
    
    # ETAPA 1: EXTRAÇÃO DE DADOS (Collect)
    for i, pergunta in enumerate(PERGUNTAS):
        resp = entrada_valida(i + 1, pergunta)
        respostas.append(resp)
        
    # ETAPA 2: TRANSFORMAÇÃO DE DADOS (Transform)
    # A lógica abaixo substitui dezenas de linhas de cálculos manuais.
    # Como as perguntas se repetem a cada 18, usamos range(i, 90, 18) para agrupar.
    medias_esquemas = {}
    for i, esquema in enumerate(ESQUEMAS):
        valores_do_esquema = [respostas[idx] for idx in range(i, 90, 18)]
        media = sum(valores_do_esquema) / len(valores_do_esquema)
        medias_esquemas[esquema] = media

    # ETAPA 3: CARGA E EXIBIÇÃO (Load & View)
    print("\n" + "=" * 50)
    print(f"{verde}RESULTADOS ANALÍTICOS{reset}".center(60))
    print("=" * 50)
    
    for esquema in ESQUEMAS:
        print(f"Média - {esquema.ljust(35)}: {medias_esquemas[esquema]:.2f}")
        
    salvar_csv(nome, medias_esquemas)
    
    input("\nPressione ENTER para sair...")

# Execução do script
if __name__ == '__main__':
    main()