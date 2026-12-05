---
id: 1
date: 2026-12-05
tool: OpenAI Codex (local session transcript)
model: GPT-6 family (exact variant not exposed in session log)
stage: planning
---
## Prompt summary
Inspect the assignment, guide and template and identify the project to build.

## Exact prompt

````text
в папке tsis01 находятся&#x20;
"Lesson 14 - Software Engineering - TSIS 01.pdf" - сам tsis. задание
"TSIS #01 Submission Guide 1.pdf" - гайд по нему
"tsis01-template 1" - папка с примером того каким должен в итоге получиться tsis&#x20;

сейчас просмотри все и скажи какой проект нам надо вайбкодить
````

## Complete response

### Assistant commentary message 1

````text
Просмотрю задание, гайд и шаблон, затем предложу конкретный проект, который закрывает их требования.
````

### Assistant final_answer message 2

````text
Нам нужно вайбкодить **оригинальный личный сайт студента KBTU** — по сути портфолио с историей обучения. Это прямо задано в [TSIS #01](<C:/Users/backertwain/Downloads/software engeneering practice 14/tsis01/Lesson 14 - Software Engineering - TSIS 01.pdf>), а [гайд](<C:/Users/backertwain/Downloads/software engeneering practice 14/tsis01/TSIS #01 Submission Guide 1.pdf>) задаёт формат сдачи.

Я предлагаю **небольшой одностраничный сайт «Мой путь в Software Engineering»**. В нём будут: краткое представление, KBTU и специальность, прежняя школа, изученные предметы, интересы и внеучебная деятельность, достижения, проекты и навыки, планы, способ связи и короткое заявление о приватности. Все основные тексты и элементы управления должны полноценно работать на **казахском, русском и английском**, на телефоне и компьютере.

Ключевая часть TSIS — не только сайт. Нужно показать путь от требований и дизайна до тестов и публикации: репозиторий по структуре шаблона, диаграммы, минимум 6 сохранённых AI-обменов, минимум 12 тестов, отчёт, презентацию и работающий сайт на **бесплатном поддомене InfinityFree через HTTPS**. Шаблон в `tsis01-template 1` содержит заготовки этих материалов, готового проекта в нём нет.

Лучше сделать сайт без регистрации и хранения пользовательских данных: это соответствует заданию и оставляет больше времени на качество трёх языков и доказательства работы. Для содержимого мне понадобятся только те **реальные сведения о тебе**, которые ты согласен опубликовать; выдумывать биографию, достижения и результаты тестов нельзя. Дедлайн в материалах — **6 декабря 2026, 23:59 (UTC+5)**.
````

## Output used
The decision to build a personal portfolio is visible in the current project.

## Problems found
The exact original response and date are unavailable.

## Changes made
The assignment and guide were re-read against the current files on 2026-12-05.

## Verification sources
Assignment PDFs, `docs/01_requirements.md`, `README.md`.

