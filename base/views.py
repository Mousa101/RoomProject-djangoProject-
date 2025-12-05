from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Room
from .models import Message
from .models import Topic
from .forms import RoomForm
from django.db.models import Q
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import UserCreationForm
###########################
#user login form ###
###########################
def loginPage(request):
    page = 'login'
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        try:
            user = User.objects.get(username=username)
        except:
            messages.error(request,'Username not fount')
        user = authenticate(request,username = username,password = password)
        if user is not None:
            login(request,user)
            return redirect('home')
        else:
            messages.error(request,"username or password does not exist")
    context = {'page':page}
    return render(request,"base/login_register.html",context)
###########################
#user registration form ###
###########################
def registerUser(request):
    page = 'register'
    form = UserCreationForm()
    
    context = {'page':page,'form':form}
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.username = user.username.lower()
            user.save()
            login(request,user)
            return redirect('home')
        else:
            messages.error(request,"invalid form registration")
    return render(request,"base/login_register.html",context)
###########################
#user logout form ###
###########################
def logoutUser(request):
    logout(request)
    return redirect("home")

#get all rooms
def home(request):
    q=request.GET.get('q','') 
    rooms = Room.objects.filter(Q(topic__name__icontains = q)|Q(name__icontains = q)|Q(description__icontains = q))
    topics = Topic.objects.all()
    room_count = rooms.count
    room_messages = Message.objects.filter(Q(room__topic__name__icontains=q))
    context= {'rooms':rooms,'topics':topics,'room_count' : room_count,'room_messages' :room_messages}
    return render(request,'base/home.html',context)

#get room by id

def room(req,pk):
    room = Room.objects.get(id = pk)
    #creating message
    if req.method == "POST":
        message = Message.objects.create(user = req.user,
                                     room = room,
                                     body = req.POST.get('body'))
        room.participant.add(req.user)
        return redirect("room",pk = room.id)
    ############################
    ### getting all messages ###
    ############################
    room_messages = room.message_set.all()
    participants = room.participant.all()
    context= {'room':room,'room_messages':room_messages,'part':participants}
    return render(req,"base/room.html",context)
#user profile
@login_required(login_url="login/")
def userProfile(request,pk):
    user = User.objects.get(id = pk)
    rooms = user.room_set.all()
    context = {'user' : user,'rooms':rooms}
    return render(request,"base/profile.html",context)
#for creating room
@login_required(login_url="login/")
def createRoom(request):
    form = RoomForm()
    if request.method == "POST":
        form = RoomForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("home")
    context = {'form': form}
    return render(request, "base/room_form.html",context)
#for update room
@login_required(login_url="login/")
def updateRoom(request,pk):
    room = Room.objects.get(id = pk)
    form = RoomForm(instance=room)
    if request.user != room.host:
        return HttpResponse("You are not allowed here")
    if request.method == "POST" :
        form = RoomForm(request.POST,instance=room)
        if form.is_valid():
            form.save()
            return redirect("home")
    context = {'form':form}
    return render(request,'base/room_form.html',context)
#for delete room
@login_required(login_url="login/")
def deleteRoom(request,pk):
    room = Room.objects.get(id = pk)
    if request.method == "POST":
        room.delete()
        return redirect("home")
    return render(request,'base/delete.html',{'obj':room})
#delete message
@login_required(login_url="login/")
def deleteMessage(request,pk):
    msg = Message.objects.get(id = pk)
    if request.method == "POST":
        msg.delete()
        return redirect("home")
    return render(request,'base/delete.html',{'obj':msg})
#update message
@login_required(login_url="login/")
def updateMessage(request,pk):
    msg = Message.objects.get(id = pk)
    if request.user != msg.user:
        return HttpResponse("You are not allowed here")
    if request.method == "POST" :
        msg.body = request.POST.get('body')
        print(msg.body)
        msg.save()
        return redirect("room",pk = msg.room.id)
    
    context = {'msg':msg}
    return render(request,'base/update_room.html',context)
# Create your views here.