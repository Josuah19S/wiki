from django.shortcuts import render
from . import util

def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def entry(req, title):
    content = util.get_entry(title)

    if content is None:
        return render(req, "encyclopedia/error.html", {"title": title})
    
    return render(req, "encyclopedia/entry.html", {
        "title": title,
        "content": content
    })

