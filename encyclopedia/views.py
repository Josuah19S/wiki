from django.shortcuts import render, redirect
import markdown2
import random
from . import util

def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })

def entry(req, title):
    content = util.get_entry(title)

    if content is None:
        return render(req, "encyclopedia/error.html", {"title": title})
    
    md = markdown2.Markdown()
    content = md.convert(content)
    
    return render(req, "encyclopedia/entry.html", {
        "title": title,
        "content": content
    })

def search(req):
    query = req.GET.get('q', '').strip()

    if not query:
        return redirect('index')

    entries = util.list_entries()

    for entry in entries:
        if query.lower() == entry.lower():
            return redirect("entry", title=query)
    
    # Buscar substrings
    results = [e for e in entries if query.lower() in e.lower()]

    return render(req, "encyclopedia/search_results.html", {
        "results": results,
        "query": query
    })

def new_page(req):
    if req.method == "POST":
        title = req.POST.get("title").strip()
        content = req.POST.get("content").strip()

        if util.get_entry(title) is not None:
            return render(req, "encyclopedia/error.html", {
                "message": f"Error: page '{title}' already exists."
            })

        # Guardar página en disco
        util.save_entry(title, content)

        # Regirige a la página recién creada
        return redirect("entry", title=title)
    
    return render(req, "encyclopedia/new_page.html")

def edit_page(req, title):
    if req.method == "POST":
        new_content = req.POST.get("content")
        util.save_entry(title, new_content)

        # Redirige a la página actualizada
        return redirect("entry", title=title)
    
    current_content = util.get_entry(title)

    return render(req, "encyclopedia/edit_page.html", {
        "title": title,
        "content": current_content
    })

def random_page(req):
    entries = util.list_entries()
    random_entry = random.choice(entries)

    return redirect("entry", title=random_entry)

    