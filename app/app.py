from fastapi import FastAPI, HTTPException
from app.schemas import CreatePost

app = FastAPI()


post_info = {1: {'title': 'New Post', 'Content': 'Post contents go here'}, 
        2: {'title': 'Computah make this guy have a good day', 'Content': "Congratuations, you've been programmed"},
        3: {'title': 'Morning Motivation', 'Content': 'Today is a great day to pretend you know what you’re doing.'},
        4: {'title': 'System Update', 'Content': 'Your personality has been successfully upgraded to Version 2.1.'},
        5: {'title': 'Daily Reminder', 'Content': 'Drink water and try not to argue with strangers on the internet.'},
        6: {'title': 'Coffee First', 'Content': 'All problems are temporary. Coffee is eternal.'},
        7: {'title': 'Achievement Unlocked', 'Content': 'You got out of bed. Nice.'},
        8: {'title': 'Friendly Notification', 'Content': 'You are doing better than you think you are.'},
        9: {'title': 'Weather Report', 'Content': 'Forecast: 100% chance of vibes.'},
        10: {'title': 'Tiny Victory', 'Content': 'You remembered why you walked into the room.'},
        11: {'title': 'Productivity Tip', 'Content': 'Stare at your screen confidently.'},
        12: {'title': 'Lunch Thoughts', 'Content': 'Sandwiches are just edible architecture.'},
        13: {'title': 'Confidence Boost', 'Content': 'You survived every bad day so far.'},
        14: {'title': 'Late Night Idea', 'Content': 'Start a project you will never finish.'},
        15: {'title': 'Snack Break', 'Content': 'This is your sign to eat something crunchy.'},
        16: {'title': 'Mini Adventure', 'Content': 'Take the long way for no reason.'},
        17: {'title': 'Brain Status', 'Content': 'Loading… please wait.'},
        18: {'title': 'Motivational Quote', 'Content': 'Do it for the plot.'},
        19: {'title': 'Random Thought', 'Content': 'Penguins propose with pebbles.'},
        20: {'title': 'Encouragement', 'Content': 'You got this. Probably.'},
        21: {'title': 'End of Day', 'Content': 'Good job existing today.'}

        }

@app.get('/post{id}')
def find_post (id: int):
    if id not in post_info:
        raise HTTPException(status_code = 404, detail = 'Post not found')
    return post_info.get (id)


@app.get('/findall')
def find_all(limit: int):
    if limit:
        return list(post_info.values())[:limit]
    return post_info

@app.post ('/createpost')
def create_post(post: CreatePost):
    new_post = {'title': post.title, 'content': post.content}
    post_info[max(post_info.keys())+ 1] = new_post
    return new_post
