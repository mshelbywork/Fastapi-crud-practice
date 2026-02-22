from fastapi import FastAPI

app = FastAPI()

text = {1: {'user info': 'post stuff goes here'}, 2: {'G.Bush': "Jet fuel can't melt steel beams"}}

text = {1: {'title': 'New Post', 'Content': 'Post contents go here'}, 2: {'title': 'Computah make this guy have a good day', 'Content': "Congratuations, you've been programmed"}}

@app.get('/post{id}')
def find_post (id: int):
    return text.get (id)


@app.get('/findall')
def find_all():
    return text