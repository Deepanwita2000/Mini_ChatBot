from django.shortcuts import render
from django.http import HttpRequest,HttpResponse,JsonResponse
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
load_dotenv()
def home(request):
    if request.method == 'POST':
        print(request.POST , type(request.POST)) # dict
        question = request.POST.get("quest" , "").strip()
        print(question)
        groq_api_key = os.getenv('GROQ_API_KEY')
        llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0,
        groq_api_key=groq_api_key
            # other params...
        )
        response=llm.invoke(question)
        print(response.content)
        return JsonResponse({"answere":response.content})
    return render(request , 'chatbox.html')


    #