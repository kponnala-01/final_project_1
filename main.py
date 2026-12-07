
from drafter import *
from dataclasses import dataclass


hide_debug_information()
set_website_title("Word counter")
set_website_framed(False)
set_site_information(
    "Krutika",
    "Word count",
    ["LLM-Krutika"],
    ["CS1_Final_Project_1_Design-Krutika",
     "CS1_Final_Project_0_Pick_Problem_Krutika"],
    ["https://github.com/kponnala-01/final_project_1"],
    server=None
)


@dataclass
class TextData:
    text: str
    word_count: int


@dataclass
class State:
    texts: list[TextData]
    longest_text: TextData
    total_words: int
    average_word: float




@route
def index(state: State) -> Page:
    return Page(state, [
        Header("Word counter"),
        Button("Compare", "text_compare"),
        Button("Display", "text_display"),
        Button("Enter text", "text_entry"),
    ])


@route
def text_entry(state: State) -> Page:
    return Page(state, [
        Header("Enter Texts"),
        Button("Home", "index"),
        TextArea("name"),
        Button("Enter", "enter"),
        Button("Back", "index")
    ])


@route
def text_display(state: State) -> Page:
    if len(state.texts) < 2:
        return Page(state, [
            Header("Display"),
            Text("Please at least two texts first."),
            Button("Home", "index"), Button("Enter text", "text_entry")
        ])
    return_page = [Header("Texts Being Compared"), Button("Home", "index")]
    for i in range(len(state.texts)):
        return_page.append(Header("Text " + str(i+1)))
        return_page.append(Text(state.texts[i].text))
        return_page.append(Text("Word Count: " + str(state.texts[i].word_count)))
    return_page.extend(["Average Wordcount:",
         Text(str(state.average_word)),
        "Total words:",
         Text(str(state.total_words)),

        Button("Compare Texts", "text_compare")])
    return Page(state, return_page)


@route
def text_compare(state: State) -> Page:
    if len(state.texts) < 2:
        return Page(state, [
            Header("Compare"),
            Text("Please enter both texts first."),
            Button("Home", "index"),
            Button("Enter text", "text_entry")
        ])

    return Page(state, [
        Header("Compare"),
        Button("Home", "index"),

        Text("Choose the first text:"),
        SelectBox("first", [
            i.text for i in state.texts
        ]),

        Text("Choose the second text:"),
        SelectBox("second", [
             i.text for i in state.texts
        ]),

        Button("Compare Texts", "compare_selected")
    ])
@route
def compare_selected(state: State, first: str, second: str) -> Page:

    if first == second:
        return Page(state, [
            Header("Compare"),
            Text("Please select two different texts."),
            Button("Back", "text_compare")
        ])

    if len(first.split()) > len(second.split()):
        longest = first
    else:
        longest = second

    return Page(state, [
        Header("Comparison Results"),
        Text("Longest Text:"),
        Text(longest),
        Button("Home", "index"),
        Button("Back", "text_compare")
    ])



@route
def enter(state: State, name: str) -> Page:
    words = name.split()
    count = min(len(words), 5000)
    new_text = TextData(name, count)
    state.texts.append(new_text)
    state.total_words += count
    state.average_word = state.total_words / len(state.texts)
    if state.longest_text == None:
        state.longest_text = new_text
    elif new_text.word_count > state.longest_text.word_count:
        state.longest_text = new_text
    return text_entry(state)


@route
def update(state: State, new_text2: str) -> Page:
    if len(state.texts) != 1:
        return text_entry(state)

    words = new_text2.split()
    count = min(len(words), 5000)

    second_text = TextData(new_text2, count)
    state.texts.append(second_text)

    state.total_words += count
    state.average_word = state.total_words / len(state.texts)

    return text_compare(state)
    
state = State([], None, 0, 0)

enter(state, "Hello world")
assert_equal(state.texts[0].word_count, 2)

update(state, "hi")
assert_equal(state.texts[1].word_count, 1)

assert_equal(state.total_words, 3)
assert_equal(state.average_word, 1.5)
assert_equal(state.longest_text.text, "Hello world")

start_server(State([], None, 0, 0))




