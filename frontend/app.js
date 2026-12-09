const TEXT = {
  pt: {home:"Início", lessons:"Aulas", sql:"Laboratório SQL", wa:"WhatsApp", progress:"Meu progresso", footer:"Fundamentos de tecnologia em português brasileiro e inglês.", tag:"TECNOLOGIA COMEÇA COM UM PASSO", hero:"Aprenda Python e SQL no seu ritmo.", heroText:"Aulas curtas, exemplos práticos e apoio pelo WhatsApp para construir fundamentos e se preparar para uma carreira tech.", done:"Aulas grátis concluídas", paths:"Trilhas", daily:"10 min por dia", next:"Seu próximo passo", begin:"Começar aula grátis", skills:"Lógica de programação · consultas a dados · projetos para portfólio · vocabulário técnico essencial", free:"GRÁTIS", paid:"CURSO COMPLETO", fullTitle:"Desbloqueie todo o material do curso", fullText:"Acesso ao curso completo de Python e SQL, exercícios, projetos e materiais de apoio, com pagamento único e sem assinatura.", price:"R$ 89,90 BRL · pagamento único", noSub:"Sem mensalidade ou assinatura.", email:"Seu e-mail", buy:"Comprar curso completo", privacy:"Usaremos seu e-mail para iniciar o pagamento. Consulte a política de privacidade antes do lançamento.", setup:"O checkout ainda precisa ser conectado à conta Stripe do curso.", lessonChoice:"Escolha uma aula", example:"Exemplo", practice:"Pratique", answer:"Ver uma resposta possível", run:"Executar código", runSql:"Executar consulta", result:"Saída do programa", sqlResults:"Resultados da consulta SQL", sandbox:"Este ambiente aceita o básico de Python. Importações, arquivos e acesso à rede ficam desativados.", sqlIntro:"Consulte os dados de exemplo. Cada execução começa com uma cópia nova do banco.", tables:"Tabelas disponíveis", sqlTip:"Tente: SELECT name FROM students WHERE city = 'Salvador';", locked:"Esta aula faz parte do curso completo.", complete:"Marcar como concluída", completed:"Aula concluída!", waIntro:"Aulas curtas e lembretes de estudo pelo WhatsApp. As mensagens reais só serão ativadas quando a conta oficial estiver configurada.", preview:"Prévia da conversa", reply:"Escreva uma mensagem", send:"Enviar", progressIntro:"Acompanhe suas aulas concluídas.", finished:"{n} de {total} aulas grátis concluídas", first:"Sua primeira aula grátis está esperando por você.", career:"Dica de carreira: publique projetos pequenos no GitHub e pratique explicar suas decisões.", start:"Comece grátis", error:"Não foi possível conectar ao serviço. Tente novamente em instantes.", apiConfig:"A API ainda não está conectada. Configure frontend/config.js com o domínio Railway.", queryError:"Erro SQL", retry:"Tentar novamente", payConfirm:"Pagamento confirmado. Carregando o curso completo…", noOutput:"Programa executado sem imprimir uma saída.", whatsappBot:"Boa! Escreva Python ou SQL para receber uma dica."
  },
  en: {home:"Home", lessons:"Lessons", sql:"SQL Lab", wa:"WhatsApp", progress:"My progress", footer:"Tech fundamentals in Brazilian Portuguese and English.", tag:"TECHNOLOGY STARTS WITH ONE STEP", hero:"Learn Python and SQL at your own pace.", heroText:"Short lessons, practical examples, and WhatsApp support to build strong fundamentals for a tech career.", done:"Free lessons completed", paths:"Learning paths", daily:"10 min a day", next:"Your next step", begin:"Start a free lesson", skills:"Programming logic · data queries · portfolio projects · essential technical vocabulary", free:"FREE", paid:"FULL COURSE", fullTitle:"Unlock all course materials", fullText:"Get the complete Python and SQL course, exercises, projects, and supporting materials with one payment and no subscription.", price:"R$ 89.90 BRL · one-time payment", noSub:"No monthly fee or subscription.", email:"Your email", buy:"Buy the full course", privacy:"We use your email to start checkout. Add the privacy notice before launch.", setup:"Checkout still needs to be connected to the course Stripe account.", lessonChoice:"Choose a lesson", example:"Example", practice:"Practice", answer:"Show a possible answer", run:"Run code", runSql:"Run query", result:"Program output", sqlResults:"SQL query results", sandbox:"This runner supports beginner Python. Imports, file access, and network access are disabled.", sqlIntro:"Query the sample data. Each run starts with a fresh copy of the database.", tables:"Available tables", sqlTip:"Try: SELECT name FROM students WHERE city = 'Salvador';", locked:"This lesson is part of the full course.", complete:"Mark complete", completed:"Lesson complete!", waIntro:"Short lessons and study reminders over WhatsApp. Real messages will be enabled after the official account is configured.", preview:"Conversation preview", reply:"Write a message", send:"Send", progressIntro:"Track the lessons you have completed.", finished:"{n} of {total} free lessons completed", first:"Your first free lesson is waiting for you.", career:"Career tip: publish small projects on GitHub and practice explaining your decisions.", start:"Start for free", error:"Could not connect to the service. Please try again.", apiConfig:"The API is not connected yet. Set the Railway domain in frontend/config.js.", queryError:"SQL error", retry:"Try again", payConfirm:"Payment confirmed. Loading your full course…", noOutput:"Program ran successfully without printed output.", whatsappBot:"Great! Type Python or SQL for a tip."
  }
};

const CATALOG = [
  ["hello", "Seu primeiro programa", "Your first program", "Semana 1 · Python", "Week 1 · Python", true, "python"],
  ["select", "Sua primeira consulta SQL", "Your first SQL query", "Semana 1 · SQL", "Week 1 · SQL", true, "sql"],
  ["variables", "Variáveis e tipos", "Variables and types", "Semana 2 · Python", "Week 2 · Python", false, "python"],
  ["if", "Decisões com if", "Decisions with if", "Semana 3 · Python", "Week 3 · Python", false, "python"],
  ["for", "Repetições com for", "Loops with for", "Semana 4 · Python", "Week 4 · Python", false, "python"],
  ["where", "Filtrar com WHERE", "Filter with WHERE", "Semana 5 · SQL", "Week 5 · SQL", false, "sql"],
  ["group", "Contar e agrupar", "Count and group", "Semana 6 · SQL", "Week 6 · SQL", false, "sql"],
  ["project", "Mini projeto: mapa de estudos", "Mini project: study planner", "Semana 7 · Carreira", "Week 7 · Career", false, "sql"],
  ["lists", "Listas e coleções", "Lists and collections", "Semana 2 · Python", "Week 2 · Python", false, "python"],
  ["functions", "Funções reutilizáveis", "Reusable functions", "Semana 3 · Python", "Week 3 · Python", false, "python"],
  ["debug", "Erros e depuração", "Errors and debugging", "Semana 4 · Python", "Week 4 · Python", false, "python"],
  ["order", "Ordenar resultados", "Sort query results", "Semana 5 · SQL", "Week 5 · SQL", false, "sql"],
  ["joins", "Combinar tabelas com JOIN", "Combine tables with JOIN", "Semana 6 · SQL", "Week 6 · SQL", false, "sql"],
  ["portfolio", "Projeto de portfólio e GitHub", "Portfolio project and GitHub", "Semana 8 · Carreira", "Week 8 · Career", false, "markdown"]
];

const FREE = {
  hello: {body:{pt:"Python é usada para automatizar tarefas, criar produtos digitais e analisar dados. Um programa é uma sequência de instruções.",en:"Python is used to automate tasks, build digital products, and analyze data. A program is a sequence of instructions."},code:"name = 'Ana'\nprint(f'Hello, {name}!')",task:{pt:"Troque Ana pelo seu nome e execute o código.",en:"Replace Ana with your name and run the code."},answer:{pt:"Hello, seu nome!",en:"Hello, your name!"}},
  select:{body:{pt:"SQL conversa com bancos de dados. SELECT escolhe colunas e FROM indica a tabela.",en:"SQL is used to work with databases. SELECT chooses columns and FROM names the table."},code:"SELECT name, city\nFROM students;",task:{pt:"Consulte nome e trilha dos alunos com SQL.",en:"Query the students' names and learning tracks."},answer:{pt:"SELECT name, track FROM students;",en:"SELECT name, track FROM students;"}}
};

const state = {
  lang: localStorage.getItem("cbp_language") || "pt",
  page: "home",
  selected: "hello",
  done: JSON.parse(localStorage.getItem("cbp_done") || "[]"),
  sessionId: localStorage.getItem("cbp_course_session") || "",
  unlocked: false,
  paidCache: {},
  chat: [{from:"bot", text:"Oi! / Hi! Sou a tutora do Código de Bolso. Vamos aprender no seu ritmo. / Let's learn at your pace."}]
};

const $ = (selector) => document.querySelector(selector);
const esc = (value) => String(value ?? "").replace(/[&<>"']/g, ch => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[ch]));
const copy = () => TEXT[state.lang];
const lessonMeta = (id) => CATALOG.find(item => item[0] === id);
const apiBase = () => {
  const configured = (window.CBP_CONFIG?.apiBaseUrl || "").trim().replace(/\/$/, "");
  if (configured) return configured;
  if (["localhost", "127.0.0.1"].includes(location.hostname)) return "http://127.0.0.1:8001";
  throw new Error(copy().apiConfig);
};
async function api(path, options={}) {
  const response = await fetch(`${apiBase()}${path}`, {headers:{"Content-Type":"application/json", ...(options.headers||{})}, ...options});
  const data = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(data.detail || copy().error);
  return data;
}
function saveProgress() { localStorage.setItem("cbp_done", JSON.stringify(state.done)); }
function nav() {
  const t=copy(), items=[["home",t.home],["lessons",t.lessons],["sql",t.sql],["wa",t.wa],["progress",t.progress]];
  $("#navigation").innerHTML=items.map(([id,label])=>`<button data-page="${id}" ${state.page===id?'aria-current="page"':''}>${esc(label)}</button>`).join("");
}
function renderHome() {
  const t=copy(), complete=state.done.filter(id=>lessonMeta(id)?.[5]).length;
  const next=CATALOG.find(item=>item[5]&&!state.done.includes(item[0]))||CATALOG[0];
  $("#app").innerHTML=`<section class="hero"><span class="eyebrow">${esc(t.tag)}</span><h1>${esc(t.hero)}</h1><p>${esc(t.heroText)}</p><button class="button primary" data-page="lessons">${esc(t.begin)}</button></section>
  <section class="grid" aria-label="Resumo do curso"><div class="metric"><strong>${complete}/2</strong><span>${esc(t.done)}</span></div><div class="metric"><strong>Python + SQL</strong><span>${esc(t.paths)}</span></div><div class="metric"><strong>${esc(t.daily)}</strong><span>${esc(t.paths)}</span></div></section>
  <section class="section"><div class="section-head"><h2>${esc(t.next)}</h2><span class="badge">${esc(t.free)}</span></div><article class="panel"><h3>${esc(state.lang==='pt'?next[1]:next[2])}</h3><p>${esc(FREE[next[0]]?.body[state.lang]||"")}</p><button class="button" data-lesson="${next[0]}">${esc(t.begin)}</button></article></section>
  <section class="section"><h2>${esc(t.skills)}</h2><p class="muted">${esc(t.heroText)}</p></section>${state.unlocked?'':offerHTML()}`;
}
function offerHTML(){const t=copy();return `<section class="offer section"><span class="badge">${esc(t.paid)}</span><h2>${esc(t.fullTitle)}</h2><p>${esc(t.fullText)}</p><p><strong>${esc(t.price)}</strong></p><p class="muted">${esc(t.noSub)}</p><div class="field"><label for="purchase-email">${esc(t.email)}</label><input id="purchase-email" type="email" autocomplete="email" required></div><button class="button primary" data-action="checkout">${esc(t.buy)}</button><p class="muted">${esc(t.privacy)}</p><div id="checkout-status" aria-live="polite"></div></section>`;}
function lessonData(id){return FREE[id]||state.paidCache[id]||null;}
async function getPaidLesson(id){if(state.paidCache[id])return state.paidCache[id];if(!state.sessionId)throw new Error(copy().locked);const data=await api(`/course/lesson/${encodeURIComponent(id)}?session_id=${encodeURIComponent(state.sessionId)}`);state.paidCache[id]=data;return data;}
async function renderLessons(){
  const t=copy(), meta=lessonMeta(state.selected)||CATALOG[0];
  const sidebar=CATALOG.map(item=>{const isFree=item[5], unlocked=state.unlocked||isFree;return `<button class="nav lesson-choice ${state.selected===item[0]?'active':''}" data-lesson="${item[0]}">${esc(state.lang==='pt'?item[1]:item[2])}<small>${esc(unlocked?t.free:t.paid)} · ${esc(state.lang==='pt'?item[3]:item[4])}</small></button>`}).join("");
  const locked=!meta[5]&&!state.unlocked;
  let lesson=lessonData(meta[0]);
  let loading="";
  if(!locked&&!lesson){loading=`<div class="status info">${esc(t.retry)}</div>`;try{lesson=await getPaidLesson(meta[0]);}catch(e){loading=`<div class="status error">${esc(e.message)}</div>`;}}
  const content=locked?`<article class="lesson-card"><span class="badge locked">${esc(t.paid)}</span><h2>${esc(state.lang==='pt'?meta[1]:meta[2])}</h2><p>${esc(t.locked)}</p>${offerHTML()}</article>`:lesson?lessonHTML(meta,lesson):loading;
  $("#app").innerHTML=`<h1>${esc(t.lessons)}</h1><div class="course-layout"><aside class="lesson-list" aria-label="${esc(t.lessonChoice)}">${sidebar}</aside><section>${content||loading}</section></div>`;
}
function lessonHTML(meta,lesson){
  const t=copy(), sql=lesson.type==="sql"||meta[6]==="sql", markdown=lesson.type==="markdown";
  const code=lesson.code||"", runner=sql?`<label class="field"><span>${esc(t.practice)}</span><textarea class="editor sql-editor" id="lesson-code" aria-label="${esc(t.practice)}">${esc(code)}</textarea></label><button class="button primary" data-action="run-sql" data-target="lesson-code">${esc(t.runSql)}</button><div id="run-status" aria-live="polite"></div>`:markdown?`<pre class="output">${esc(code)}</pre>`:`<label class="field"><span>${esc(t.practice)}</span><textarea class="editor" id="lesson-code" aria-label="${esc(t.practice)}">${esc(code)}</textarea></label><p class="muted">${esc(t.sandbox)}</p><button class="button primary" data-action="run-python" data-target="lesson-code">${esc(t.run)}</button><div id="run-status" aria-live="polite"></div>`;
  const answer=lesson.answer?.[state.lang]||"";
  const done=state.done.includes(meta[0]);
  return `<article class="lesson-card"><span class="badge">${esc(meta[5]?t.free:t.paid)}</span><p class="eyebrow">${esc(state.lang==='pt'?meta[3]:meta[4])}</p><h2>${esc(state.lang==='pt'?meta[1]:meta[2])}</h2><p>${esc(lesson.body?.[state.lang]||"")}</p><h3>${esc(t.example)}</h3>${runner}<p class="lesson-task"><strong>${esc(t.practice)}:</strong> ${esc(lesson.task?.[state.lang]||"")}</p>${answer?`<details><summary>${esc(t.answer)}</summary><pre>${esc(answer)}</pre></details>`:''}<div class="actions"><button class="button" data-action="complete" data-lesson-id="${meta[0]}" ${done?'disabled':''}>${esc(done?t.completed:t.complete)}</button>${done?'<span class="badge">✓</span>':''}</div></article>`;
}
function renderSql(){const t=copy();$("#app").innerHTML=`<h1>${esc(t.sql)}</h1><section class="panel"><p>${esc(t.sqlIntro)}</p><details><summary>${esc(t.tables)}</summary><pre>students(id, name, city, track)\n1 | Ana | Recife | Python\n2 | João | Salvador | SQL\n3 | Lia | Salvador | Python\n4 | Caio | São Paulo | SQL\n\nenrollments(student_id, course)\n1 | Python Basics\n1 | SQL Basics\n2 | SQL Basics\n3 | Data Skills\n4 | Python Basics</pre></details><label class="field"><span>${esc(t.sql)}</span><textarea class="editor sql-editor" id="sql-query" aria-label="${esc(t.sql)}">SELECT name, track FROM students;</textarea></label><button class="button primary" data-action="run-sql" data-target="sql-query">${esc(t.runSql)}</button><p class="muted">${esc(t.sqlTip)}</p><div id="run-status" aria-live="polite"></div></section>`;}
function renderWhatsApp(){const t=copy();$("#app").innerHTML=`<h1>${esc(t.wa)}</h1><p>${esc(t.waIntro)}</p><section class="panel chat" id="chat-log" aria-label="${esc(t.preview)}">${state.chat.map(m=>`<div class="bubble ${m.from==='user'?'user':''}">${esc(m.text)}</div>`).join("")}</section><form id="chat-form" class="field"><label for="chat-message">${esc(t.reply)}</label><div class="actions"><input id="chat-message" type="text" required><button class="button primary" type="submit">${esc(t.send)}</button></div></form>`;}
function renderProgress(){const t=copy(),n=state.done.filter(id=>lessonMeta(id)?.[5]).length;$("#app").innerHTML=`<h1>${esc(t.progress)}</h1><p>${esc(t.progressIntro)}</p><section class="panel"><div class="progress-track" role="progressbar" aria-label="${esc(t.done)}" aria-valuenow="${n}" aria-valuemin="0" aria-valuemax="2"><div class="progress-fill" style="width:${n*50}%"></div></div><p>${esc(t.finished.replace("{n}",n).replace("{total}",2))}</p><ul>${state.done.map(id=>{const m=lessonMeta(id);return m?`<li>${esc(state.lang==='pt'?m[1]:m[2])}</li>`:''}).join("")||`<li>${esc(t.first)}</li>`}</ul><p>${esc(t.career)}</p></section>`;}
function render(){document.documentElement.lang=state.lang==='pt'?'pt-BR':'en';$("#language").value=state.lang;$("#footer").textContent=copy().footer;nav();if(state.page==='home')renderHome();else if(state.page==='lessons')renderLessons();else if(state.page==='sql')renderSql();else if(state.page==='wa')renderWhatsApp();else renderProgress();}
async function verifyCheckout(){const returnedId=new URLSearchParams(location.search).get("checkout_session_id");const id=returnedId||state.sessionId;if(!id)return;try{const result=await api(`/verify-session?session_id=${encodeURIComponent(id)}`);if(result.paid){state.sessionId=id;state.unlocked=true;localStorage.setItem("cbp_course_session",id);if(returnedId){history.replaceState({},"",location.pathname);alert(copy().payConfirm);}render();}else if(returnedId){$("#checkout-status")?.classList.add("status","error");if($("#checkout-status"))$("#checkout-status").textContent=copy().retry;}}catch(e){console.error(e);if(returnedId&&$("#checkout-status"))$("#checkout-status").textContent=e.message;}}
async function checkout(){const email=$("#purchase-email")?.value.trim();const status=$("#checkout-status");if(!email){if(status){status.className="status error";status.textContent=copy().email;}return;}try{if(status){status.className="status info";status.textContent=copy().retry;}const result=await api("/checkout",{method:"POST",body:JSON.stringify({email,language:state.lang})});location.href=result.url;}catch(e){if(status){status.className="status error";status.textContent=e.message;}}}
async function runCode(action,target){const input=document.getElementById(target);const status=$("#run-status");if(!input)return;try{if(status){status.innerHTML=`<p class="muted">${esc(copy().retry)}</p>`;}if(action==='run-python'){const result=await api("/run-python",{method:"POST",body:JSON.stringify({code:input.value})});if(status)status.innerHTML=`<h3>${esc(copy().result)}</h3><pre class="output">${esc(result.output||copy().noOutput)}</pre>`;}else{const result=await api("/run-sql",{method:"POST",body:JSON.stringify({query:input.value})});if(result.columns){const head=result.columns.map(x=>`<th>${esc(x)}</th>`).join("");const rows=result.rows.map(row=>`<tr>${row.map(cell=>`<td>${esc(cell)}</td>`).join("")}</tr>`).join("");if(status)status.innerHTML=`<h3>${esc(copy().sqlResults)}</h3><div class="result-table"><table><thead><tr>${head}</tr></thead><tbody>${rows}</tbody></table></div>`;}else if(status){status.innerHTML=`<pre class="output">${esc(result.message||"")}</pre>`;}}}catch(e){if(status){status.className="status error";status.textContent=e.message;}}}

document.addEventListener("click",async event=>{
  const page=event.target.closest("[data-page]");if(page){state.page=page.dataset.page;render();$("#app").focus();return;}
  const lesson=event.target.closest("[data-lesson]");if(lesson){state.selected=lesson.dataset.lesson;state.page="lessons";render();return;}
  const button=event.target.closest("[data-action]");if(!button)return;
  if(button.dataset.action==="checkout"){checkout();return;}
  if(button.dataset.action==="run-python"||button.dataset.action==="run-sql"){runCode(button.dataset.action,button.dataset.target);return;}
  if(button.dataset.action==="complete"){const id=button.dataset.lessonId;if(!state.done.includes(id)){state.done.push(id);saveProgress();render();}}
});
$("#language").addEventListener("change",event=>{state.lang=event.target.value;localStorage.setItem("cbp_language",state.lang);render();});
document.addEventListener("submit",event=>{if(event.target.id!=="chat-form")return;event.preventDefault();const message=$("#chat-message").value.trim();if(!message)return;state.chat.push({from:"user",text:message});state.chat.push({from:"bot",text:copy().whatsappBot});render();});
render();verifyCheckout();
