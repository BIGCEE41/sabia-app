import os
import sqlite3
import requests
from python_sandbox import run_python

import streamlit as st

st.set_page_config(page_title="Código de Bolso | Pocket Code", page_icon=":material/smartphone:", layout="centered")

LESSONS = [
    {"id":"hello", "week":{"pt":"Semana 1 · Python","en":"Week 1 · Python"}, "title":{"pt":"Seu primeiro programa","en":"Your first program"}, "body":{"pt":"Python é uma linguagem usada para automatizar tarefas, criar produtos digitais e analisar dados. Um programa é uma sequência de instruções.","en":"Python is used to automate tasks, build digital products, and analyze data. A program is a sequence of instructions."}, "code":"name = 'Ana'\nprint(f'Hello, {name}!')", "task":{"pt":"Troque Ana pelo seu nome e execute o código.","en":"Replace Ana with your name and run the code."}, "answer":{"pt":"Hello, seu nome!","en":"Hello, your name!"}, "free":True},
    {"id":"select", "week":{"pt":"Semana 1 · SQL","en":"Week 1 · SQL"}, "title":{"pt":"Sua primeira consulta SQL","en":"Your first SQL query"}, "body":{"pt":"SQL conversa com bancos de dados. SELECT escolhe colunas e FROM indica a tabela.","en":"SQL is used to work with databases. SELECT chooses columns and FROM names the table."}, "code":"SELECT name, city\nFROM students;", "task":{"pt":"Consulte nome e trilha dos alunos com SQL.","en":"Query the students' names and learning tracks."}, "answer":{"pt":"SELECT name, track FROM students;","en":"SELECT name, track FROM students;"}, "free":True},
    {"id":"variables", "week":{"pt":"Semana 2 · Python","en":"Week 2 · Python"}, "title":{"pt":"Variáveis e tipos","en":"Variables and types"}, "body":{"pt":"Variáveis guardam valores. Texto usa str, números inteiros usam int e valores decimais usam float.","en":"Variables store values. Text uses str, whole numbers use int, and decimal numbers use float."}, "code":"city = 'Recife'\nage = 22\nprint(f'{city}: {age} years old')", "task":{"pt":"Crie uma variável chamada curso com o texto 'Python'.","en":"Create a variable named course with the text 'Python'."}, "answer":{"pt":"curso = 'Python'","en":"course = 'Python'"}, "free":False},
    {"id":"if", "week":{"pt":"Semana 3 · Python","en":"Week 3 · Python"}, "title":{"pt":"Decisões com if","en":"Decisions with if"}, "body":{"pt":"Use if e else para escolher o que o programa faz. A indentação organiza os blocos.","en":"Use if and else to choose what your program does. Indentation organizes the code blocks."}, "code":"score = 8\nif score >= 7:\n    print('Passed')\nelse:\n    print('Keep practicing')", "task":{"pt":"Mude a nota para 5 e observe a saída.","en":"Change the score to 5 and observe the output."}, "answer":{"pt":"A saída será: Vamos praticar mais","en":"The output will be: Keep practicing"}, "free":False},
    {"id":"for", "week":{"pt":"Semana 4 · Python","en":"Week 4 · Python"}, "title":{"pt":"Repetições com for","en":"Loops with for"}, "body":{"pt":"Um loop repete instruções. for é ótimo para percorrer uma lista de itens.","en":"A loop repeats instructions. for is useful for going through a list of items."}, "code":"skills = ['Python', 'SQL', 'Git']\nfor skill in skills:\n    print(skill)", "task":{"pt":"Adicione 'Excel' à lista e execute novamente.","en":"Add 'Excel' to the list and run it again."}, "answer":{"pt":"Python, SQL, Git e Excel, um por linha","en":"Python, SQL, Git, and Excel, one per line"}, "free":False},
    {"id":"where", "week":{"pt":"Semana 5 · SQL","en":"Week 5 · SQL"}, "title":{"pt":"Filtrar com WHERE","en":"Filter with WHERE"}, "body":{"pt":"WHERE filtra linhas. Use aspas simples para comparar texto.","en":"WHERE filters rows. Use single quotes to compare text values."}, "code":"SELECT name, city\nFROM students\nWHERE city = 'Salvador';", "task":{"pt":"Encontre alunos com trilha Python.","en":"Find students on the Python track."}, "answer":{"pt":"SELECT name FROM students WHERE track = 'Python';","en":"SELECT name FROM students WHERE track = 'Python';"}, "free":False},
    {"id":"group", "week":{"pt":"Semana 6 · SQL","en":"Week 6 · SQL"}, "title":{"pt":"Contar e agrupar","en":"Count and group"}, "body":{"pt":"COUNT conta registros. GROUP BY reúne linhas que têm o mesmo valor.","en":"COUNT counts records. GROUP BY collects rows that share a value."}, "code":"SELECT track, COUNT(*) AS total\nFROM students\nGROUP BY track;", "task":{"pt":"Veja quantos alunos há em cada cidade.","en":"Count how many students are in each city."}, "answer":{"pt":"GROUP BY cidade","en":"GROUP BY city"}, "free":False},
    {"id":"lists", "week":{"pt":"Semana 2 · Python","en":"Week 2 · Python"}, "title":{"pt":"Listas e coleções","en":"Lists and collections"}, "body":{"pt":"Listas guardam vários valores em uma ordem. Você pode adicionar itens e percorrer cada valor com for.","en":"Lists store multiple values in order. You can add items and loop through each value with for."}, "code":"topics = ['Python', 'SQL']\ntopics.append('Git')\nfor topic in topics:\n    print(topic)", "task":{"pt":"Adicione 'entrevistas' à lista e imprima todos os tópicos.","en":"Add 'interviews' to the list and print every topic."}, "answer":{"pt":"Use topics.append('entrevistas')","en":"Use topics.append('interviews')"}, "free":False},
    {"id":"functions", "week":{"pt":"Semana 3 · Python","en":"Week 3 · Python"}, "title":{"pt":"Funções reutilizáveis","en":"Reusable functions"}, "body":{"pt":"Funções agrupam passos com um nome. Parâmetros recebem dados e return devolve um resultado.","en":"Functions group steps under a name. Parameters receive data and return sends back a result."}, "code":"def greet(name):\n    return f'Hello, {name}!'\n\nprint(greet('Ana'))", "task":{"pt":"Crie uma função que receba um preço e devolva o valor com 10% de desconto.","en":"Write a function that takes a price and returns the price after a 10% discount."}, "answer":{"pt":"def com_desconto(preco): return preco * 0.9","en":"def discounted(price): return price * 0.9"}, "free":False},
    {"id":"debug", "week":{"pt":"Semana 4 · Python","en":"Week 4 · Python"}, "title":{"pt":"Erros e depuração","en":"Errors and debugging"}, "body":{"pt":"Leia a mensagem de erro de cima para baixo: ela costuma indicar o tipo de problema e a linha. Teste uma mudança de cada vez.","en":"Read an error message carefully: it often points to the problem type and line. Change one thing at a time as you debug."}, "code":"age_text = '22'\nage = int(age_text)\nprint(age + 1)", "task":{"pt":"O que acontece se você tentar int('vinte e dois')? Como poderia validar a entrada?","en":"What happens if you try int('twenty-two')? How could you validate the input?"}, "answer":{"pt":"A conversão gera ValueError; valide o formato ou trate o erro.","en":"The conversion raises ValueError; validate the input or handle the exception."}, "free":False},
    {"id":"order", "week":{"pt":"Semana 5 · SQL","en":"Week 5 · SQL"}, "title":{"pt":"Ordenar resultados","en":"Sort query results"}, "body":{"pt":"ORDER BY organiza os resultados. ASC vai do menor para o maior; DESC, do maior para o menor.","en":"ORDER BY sorts results. ASC sorts low to high; DESC sorts high to low."}, "code":"SELECT name, city\nFROM students\nORDER BY name ASC;", "task":{"pt":"Ordene os alunos por cidade em ordem decrescente.","en":"Sort the students by city in descending order."}, "answer":{"pt":"ORDER BY city DESC","en":"ORDER BY city DESC"}, "free":False},
    {"id":"joins", "week":{"pt":"Semana 6 · SQL","en":"Week 6 · SQL"}, "title":{"pt":"Combinar tabelas com JOIN","en":"Combine tables with JOIN"}, "body":{"pt":"JOIN combina linhas relacionadas entre tabelas. A condição ON indica quais colunas correspondem.","en":"JOIN combines related rows from tables. The ON condition tells SQL which columns match."}, "code":"SELECT students.name, enrollments.course\nFROM students\nJOIN enrollments ON students.id = enrollments.student_id;", "task":{"pt":"Qual coluna conecta alunos às matrículas?","en":"Which column connects students to enrollments?"}, "answer":{"pt":"students.id = enrollments.student_id","en":"students.id = enrollments.student_id"}, "free":False},
    {"id":"portfolio", "week":{"pt":"Semana 8 · Carreira","en":"Week 8 · Career"}, "title":{"pt":"Projeto de portfólio e GitHub","en":"Portfolio project and GitHub"}, "body":{"pt":"Transforme o que aprendeu em um projeto pequeno: descreva o problema, mostre como executar, inclua exemplos e explique o que você faria em seguida.","en":"Turn what you learned into a small project: explain the problem, show how to run it, include examples, and describe what you would improve next."}, "code":"README checklist:\n- Problem and intended user\n- Setup and run instructions\n- Example output\n- What I learned", "task":{"pt":"Escreva um README curto para o mapa de estudos e inclua um exemplo de consulta SQL.","en":"Write a short README for the study planner and include an example SQL query."}, "answer":{"pt":"Um README claro com objetivo, instruções, exemplo e próximos passos.","en":"A clear README with purpose, instructions, an example, and next steps."}, "free":False},
]

COPY = {
"pt": {"language":"Idioma / Language","pt":"Português","en":"English","nav":"Navegação","home":"Início","lessons":"Aulas","sql":"Laboratório SQL","wa":"WhatsApp","progress":"Meu progresso","footer":"Fundamentos de tecnologia, em português e inglês.","hero_tag":"Tecnologia começa com um passo","hero_title":"Aprenda Python e SQL no seu ritmo.","hero_text":"Aulas curtas, exemplos práticos e apoio pelo WhatsApp para construir fundamentos e se preparar para uma carreira tech.","completed":"Aulas concluídas","tracks":"Trilhas","format":"Formato","daily":"10 min por dia","next":"Seu próximo passo","start":"Começar a próxima aula","what":"O que você vai construir","skills":"Lógica de programação · consultas a dados · projetos para portfólio · vocabulário técnico essencial","lesson_title":"Trilhas de aprendizagem","choose":"Escolha uma aula","example":"Exemplo","practice":"Pratique","sql_hint":"Abra Laboratório SQL para executar consultas no banco de exemplo.","answer":"Ver uma resposta possível","mark":"Marcar aula como concluída","complete":"Aula concluída! Revise quando quiser.","free":"GRÁTIS","included":"Curso completo · pagamento único","unlock_title":"Desbloqueie todo o material do curso","unlock_text":"Tenha acesso vitalício às aulas completas, exercícios, projetos e materiais de apoio com um único pagamento. Sem mensalidade ou assinatura.","price":"Preço","price_unknown":"a definir","checkout":"Checkout ainda não conectado","checkout_hint":"O app está pronto para apresentar a oferta; falta configurar o preço e conectar um provedor de pagamento.","free_note":"As aulas marcadas GRÁTIS ficam disponíveis sem pagamento.","sql_title":"Laboratório SQL","sql_desc":"Teste consultas em uma cópia nova do banco de exemplo a cada execução.","tables":"Tabelas disponíveis","query":"Sua consulta","run":"Executar consulta","rows":"linha(s) encontrada(s).","sql_tip":"Dica: comece com SELECT name FROM students WHERE city = 'Salvador';","wa_title":"Aprender pelo WhatsApp","wa_desc":"A experiência foi pensada para mensagens curtas: uma explicação, um desafio e um lembrete.","preview":"Prévia da conversa","reply":"Responda à tutora","send":"Enviar mensagem","connect":"Conectar uma conta real","wa_connect":"O protótipo inclui um webhook para WhatsApp Cloud API. Configure as credenciais da Meta para receber e responder mensagens reais.","demo":"Sem credenciais, esta tela funciona como demonstração local.","progress_title":"Meu progresso","finished":"Você concluiu **{n} de {total} aulas gratuitas**.","done_list":"Aulas concluídas","first":"Sua primeira aula está esperando por você.","career":"Dica de carreira: salve pequenos projetos no GitHub e pratique explicar suas decisões com clareza.","locked":"Esta aula faz parte do curso completo. Desbloqueie todo o material com um único pagamento.","no_sub":"Compra única · sem assinatura","email":"Seu e-mail","buy":"Comprar curso completo","payment_error":"Não foi possível iniciar o pagamento","paid":"Pagamento confirmado! O curso completo está desbloqueado nesta sessão.","verify_error":"Ainda não foi possível confirmar o pagamento. Aguarde alguns segundos e atualize a página.","checkout_config":"Checkout indisponível: o serviço de pagamentos ainda não foi configurado."},
"en": {"language":"Language / Idioma","pt":"Português","en":"English","nav":"Navigation","home":"Home","lessons":"Lessons","sql":"SQL Lab","wa":"WhatsApp","progress":"My progress","footer":"Tech fundamentals in Portuguese and English.","hero_tag":"Technology starts with one step","hero_title":"Learn Python and SQL at your own pace.","hero_text":"Short lessons, practical examples, and WhatsApp support to build strong fundamentals for a tech career.","completed":"Lessons completed","tracks":"Learning paths","format":"Format","daily":"10 min a day","next":"Your next step","start":"Start the next lesson","what":"What you will build","skills":"Programming logic · data queries · portfolio projects · essential technical vocabulary","lesson_title":"Learning paths","choose":"Choose a lesson","example":"Example","practice":"Practice","sql_hint":"Open the SQL Lab to run queries against the sample database.","answer":"Show a possible answer","mark":"Mark lesson complete","complete":"Lesson complete! Review it anytime.","free":"FREE","included":"Full course · one-time payment","unlock_title":"Unlock all course materials","unlock_text":"Get lifetime access to full lessons, exercises, projects, and supporting materials with one payment. No monthly fee or subscription.","price":"Price","price_unknown":"to be set","checkout":"Checkout is not connected yet","checkout_hint":"The app can present the offer; the price and payment provider still need to be configured.","free_note":"Lessons marked FREE are available at no cost.","sql_title":"SQL Lab","sql_desc":"Each query runs against a fresh copy of the sample database.","tables":"Available tables","query":"Your query","run":"Run query","rows":"row(s) found.","sql_tip":"Tip: start with SELECT name FROM students WHERE city = 'Salvador';","wa_title":"Learn on WhatsApp","wa_desc":"Designed for short messages: one explanation, one challenge, and a reminder.","preview":"Conversation preview","reply":"Reply to your tutor","send":"Send message","connect":"Connect a real account","wa_connect":"This prototype includes a WhatsApp Cloud API webhook. Add Meta credentials to receive and reply to real messages.","demo":"Without credentials, this page works as a local demo.","progress_title":"My progress","finished":"You completed **{n} of {total} free lessons**.","done_list":"Completed lessons","first":"Your first lesson is waiting for you.","career":"Career tip: save small projects on GitHub and practice explaining your decisions clearly.","locked":"This lesson is part of the full course. Unlock all materials with a one-time payment.","no_sub":"One-time purchase · no subscription","email":"Your email","buy":"Buy the full course","payment_error":"Could not start payment","paid":"Payment confirmed! The full course is unlocked for this session.","verify_error":"Payment is not confirmed yet. Wait a few seconds and refresh.","checkout_config":"Checkout unavailable: the payment service is not configured yet."}
}

COPY["pt"].update({"run_code":"Executar código", "output":"Saída do programa", "runner_help":"Este ambiente aceita o básico de Python. Importações, arquivos e acesso à rede ficam desativados.", "sql_results_alt":"Resultados da consulta SQL"})
COPY["en"].update({"run_code":"Run code", "output":"Program output", "runner_help":"This runner supports beginner Python. Imports, file access, and network access are disabled.", "sql_results_alt":"SQL query results"})

def run_sql(query, lang="pt"):
    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE students (id INTEGER, name TEXT, city TEXT, track TEXT)")
    con.executemany("INSERT INTO students VALUES (?,?,?,?)", [(1, "Ana", "Recife", "Python"), (2, "João", "Salvador", "SQL"), (3, "Lia", "Salvador", "Python"), (4, "Caio", "São Paulo", "SQL")])
    con.execute("CREATE TABLE enrollments (student_id INTEGER, course TEXT)")
    con.executemany("INSERT INTO enrollments VALUES (?,?)", [(1, "Python Basics"), (1, "SQL Basics"), (2, "SQL Basics"), (3, "Data Skills"), (4, "Python Basics")])
    try:
        cur = con.execute(query)
        if cur.description:
            return cur.fetchall(), [d[0] for d in cur.description]
        if lang == "pt": return f"Consulta executada. {cur.rowcount} linha(s) alterada(s).", None
        return f"Query executed. {cur.rowcount} row(s) changed.", None
    except sqlite3.Error as exc:
        prefix = "Erro SQL" if lang == "pt" else "SQL error"
        return f"{prefix}: {exc}", None
    finally:
        con.close()


def render_course_offer(t, lang):
    st.subheader(t["unlock_title"])
    st.write(t["unlock_text"])
    display_price = os.getenv("COURSE_PRICE_DISPLAY", "R$ 89,90")
    st.markdown(f"**{t['included']}** · {t['price']}: **{display_price}**")
    st.caption(t["no_sub"])
    email = st.text_input(t["email"], key="checkout_email")
    if st.button(t["buy"], type="primary", key="buy_course"):
        if not email.strip():
            st.error(t["email"])
        else:
            api_url = os.getenv("PAYMENTS_API_URL", "http://localhost:8001").rstrip("/")
            try:
                response = requests.post(f"{api_url}/checkout", json={"email": email, "language": lang}, timeout=10)
                if response.ok:
                    st.link_button(t["buy"], response.json()["url"])
                else:
                    st.error(t["checkout_config"] if response.status_code == 503 else t["payment_error"])
            except requests.RequestException:
                st.error(t["checkout_config"])

if "done" not in st.session_state: st.session_state.done = []
if "wa_log" not in st.session_state: st.session_state.wa_log = ["🤖 Olá! / Hi! Sou a tutora do Código de Bolso. Vamos aprender no seu ritmo. / Let's learn at your pace."]
if "course_unlocked" not in st.session_state: st.session_state.course_unlocked = False
lang = st.session_state.get("lang", "pt")
t = COPY[lang]

with st.sidebar:
    st.markdown("## :material/smartphone: Código de Bolso")
    st.selectbox(COPY[lang]["language"], ["pt", "en"], format_func=lambda x: COPY[x][x], key="lang")
    lang = st.session_state.lang
    t = COPY[lang]
    page = st.radio(t["nav"], [t["home"], t["lessons"], t["sql"], t["wa"], t["progress"]])
    st.divider()
    st.caption(t["footer"])

checkout_session_id = st.query_params.get("checkout_session_id")
if checkout_session_id and not st.session_state.course_unlocked:
    api_url = os.getenv("PAYMENTS_API_URL", "http://localhost:8001").rstrip("/")
    try:
        verification = requests.get(f"{api_url}/verify-session", params={"session_id": checkout_session_id}, timeout=10)
        if verification.ok and verification.json().get("paid"):
            st.session_state.course_unlocked = True
            st.success(t["paid"])
        else:
            st.warning(t["verify_error"])
    except requests.RequestException:
        st.warning(t["verify_error"])

if page == t["home"]:
    with st.container(border=True):
        st.badge(t["hero_tag"], color="green")
        st.title(t["hero_title"])
        st.write(t["hero_text"])
    a,b,c = st.columns(3)
    free_count = sum(1 for lesson in LESSONS if lesson["free"])
    a.metric(t["completed"], f"{len(st.session_state.done)} / {free_count}")
    b.metric(t["tracks"], "Python + SQL")
    c.metric(t["format"], t["daily"])
    st.subheader(t["next"])
    next_lesson = next((x for x in LESSONS if x["free"] and x["id"] not in st.session_state.done), LESSONS[0])
    st.info(f"**{next_lesson['week'][lang]} — {next_lesson['title'][lang]}**\n\n{next_lesson['body'][lang]}")
    if st.button(t["start"], type="primary"):
        st.session_state.selected_lesson = next_lesson["id"]
        st.rerun()
    st.markdown(f"### {t['what']}")
    st.write(t["skills"])
    st.divider()
    if not st.session_state.course_unlocked:
        render_course_offer(t, lang)

elif page == t["lessons"]:
    st.title(f":material/menu_book: {t['lesson_title']}")
    selected_id = st.session_state.get("selected_lesson", "hello")
    lesson_ids = [x["id"] for x in LESSONS]
    idx = lesson_ids.index(selected_id) if selected_id in lesson_ids else 0
    chosen_id = st.selectbox(t["choose"], lesson_ids, index=idx, format_func=lambda i: f"{next(x for x in LESSONS if x['id']==i)['title'][lang]} · {t['free'] if next(x for x in LESSONS if x['id']==i)['free'] else t['included']}")
    lesson = next(x for x in LESSONS if x["id"] == chosen_id)
    st.caption(f"{lesson['week'][lang]} · {'Iniciante' if lang == 'pt' else 'Beginner'} · {t['free'] if lesson['free'] else t['included']}")
    st.header(lesson["title"][lang])
    st.write(lesson["body"][lang])
    if not lesson["free"] and not st.session_state.course_unlocked:
        st.warning(t["locked"])
        render_course_offer(t, lang)
    else:
        is_sql_lesson = "SQL" in lesson["week"][lang] or lesson["code"].lstrip().upper().startswith("SELECT")
        is_readme = lesson["id"] == "portfolio"
        st.markdown(f"**{t['example']}**")
        st.code(lesson["code"], language="sql" if is_sql_lesson else ("markdown" if is_readme else "python"))
        st.markdown(f"**{t['practice']}:** {lesson['task'][lang]}")
        if is_sql_lesson:
            st.info(t["sql_hint"])
        elif not is_readme:
            code = st.text_area(t["practice"], lesson["code"], key=f"code_{chosen_id}", height=160)
            st.caption(t["runner_help"])
            if st.button(t["run_code"], type="primary", key=f"run_{chosen_id}"):
                st.session_state.python_result = (chosen_id, code, run_python(code))
            last_result = st.session_state.get("python_result")
            if last_result and last_result[0] == chosen_id and last_result[1] == code:
                st.markdown(f"**{t['output']}**")
                st.code(last_result[2], language="text")
        with st.expander(t["answer"]): st.code(lesson["answer"][lang])
        if chosen_id in st.session_state.done: st.success(t["complete"])
        elif st.button(t["mark"], type="primary"):
            st.session_state.done.append(chosen_id)
            st.session_state.wa_log.append(f"🤖 {t['complete']} / {lesson['title'][lang]}")
            st.rerun()
    st.caption(t["free_note"])

elif page == t["sql"]:
    st.title(f":material/database: {t['sql_title']}")
    st.write(t["sql_desc"])
    with st.expander(t["tables"]):
        st.code("students(id, name, city, track)\n1 | Ana | Recife | Python\n2 | João | Salvador | SQL\n3 | Lia | Salvador | Python\n4 | Caio | São Paulo | SQL\n\nenrollments(student_id, course)\n1 | Python Basics\n1 | SQL Basics\n2 | SQL Basics\n3 | Data Skills\n4 | Python Basics")
    default_query = "SELECT name, track FROM students;"
    query = st.text_area(t["query"], default_query, height=120)
    if st.button(t["run"], type="primary"):
        rows, cols = run_sql(query, lang)
        if cols:
            st.dataframe([dict(zip(cols, row)) for row in rows], hide_index=True, alt=t["sql_results_alt"])
            st.success(f"{len(rows)} {t['rows']}")
        else: st.write(rows)
    st.caption(t["sql_tip"])

elif page == t["wa"]:
    st.title(f":material/chat: {t['wa_title']}")
    st.write(t["wa_desc"])
    left,right = st.columns([1,1])
    with left:
        st.subheader(t["preview"])
        for msg in st.session_state.wa_log[-8:]: st.info(msg)
        with st.form("wa_demo"):
            answer = st.text_input(t["reply"], placeholder="Ex.: quero praticar SQL / e.g. I want to practice SQL")
            sent = st.form_submit_button(t["send"])
        if sent and answer.strip():
            st.session_state.wa_log.extend([f"🙂 {answer.strip()}", "🤖 Boa! Escreva Python ou SQL para receber uma dica. / Great! Type Python or SQL for a tip."])
            st.rerun()
    with right:
        st.subheader(t["connect"])
        st.write(t["wa_connect"])
        st.code("WHATSAPP_TOKEN=your_meta_token\nWHATSAPP_PHONE_NUMBER_ID=your_phone_number_id\nWHATSAPP_VERIFY_TOKEN=your_verify_token\nMETA_APP_SECRET=your_app_secret", language="text")
        st.caption(t["demo"])

else:
    st.title(f":material/flag: {t['progress_title']}")
    free_count = sum(1 for lesson in LESSONS if lesson["free"])
    completed_free = sum(1 for lesson in LESSONS if lesson["free"] and lesson["id"] in st.session_state.done)
    st.progress(completed_free / free_count)
    st.write(t["finished"].format(n=completed_free, total=free_count))
    st.subheader(t["done_list"])
    completed = [lesson for lesson in LESSONS if lesson["id"] in st.session_state.done]
    if completed:
        for lesson in completed: st.write(f"✅ {lesson['title'][lang]}")
    else: st.write(t["first"])
    st.info(t["career"])
