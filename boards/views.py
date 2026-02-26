from django.shortcuts import render, get_object_or_404, redirect
from django.http import Http404
from .models import Board, Topic, Post
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .forms import PostForm

# Create your views here.

@login_required
def home(request):
    boards = Board.objects.all()
    return render(request, 'home.html', { 'boards':boards})

def board_topics(request, pk):
    board = get_object_or_404(Board, pk=pk)
    # try:
    #     board = Board.objects.get(pk=pk)
    # except Board.DoesNotExist:
    #     raise Http404
    return render(request,'topics.html', {'board':board} )

@login_required
def new_topic(request, pk):
    board = get_object_or_404(Board, pk=pk)

    if request.method == 'POST':
        print(request.POST['subject'])
        subject = request.POST['subject'] 
        message = request.POST['message']

        user = User.objects.first()

        topic = Topic.objects.create(subject=subject, board=board, starter=user)
        print(topic)
        post = Post.objects.create(
            message=message,
            topic=topic,
            created_by=user
        )

        return redirect(
            'board_topics', pk=board.pk
        )
    return render(request, 'new_topic.html', { 'board':board})
 # Redirect to the login page or any other page


def topics_posts(request, pk, topic_pk):
    topic = get_object_or_404(Topic, board__pk=pk, pk=topic_pk)
    return render(request, 'topic_posts.html', {'topic':topic})

@login_required
def reply_topic(request, pk, topic_pk):
    topic = get_object_or_404(Topic, board__pk=pk, pk=topic_pk)
    if request.method == 'POST' :
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.topic = topic
            post.created_by = request.user
            post.save()
            return redirect('topic_posts', pk=pk, topic_pk=topic_pk)
    else:
        form=PostForm()
    return render(request, 'reply_topic.html', { 'topic': topic, 'form': form})