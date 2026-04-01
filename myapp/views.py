import datetime
import smtplib

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import make_password
from django.core.files.storage import FileSystemStorage
from django.http import JsonResponse, HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth.models import User, Group

# Create your views here.
from myapp.models import *


# user=User.objects.get(username="aashish@gmail.com")
# user.set_password('Aashish@123')
# user.save()

def login_get(request):
    return render(request,'loginindex.html')

def login_post(request):
    username=request.POST['username']
    password=request.POST['password']
    user=authenticate(request,username=username,password=password)
    if user is not None:
        login(request,user)
        if user.is_superuser:
            messages.success(request, 'login successfully')
            return redirect('/myapp/admhome_get/')

        elif user.groups.filter(name='Student').exists():
            d=request.user
            ss=Student.objects.get(AUTHUSER=d)
            if ss.status == "approved":
                messages.error(request,'login successfully')
                return redirect('/myapp/stuhome_get/')
            else:
                messages.error(request, 'Wait for admin approval')
                return redirect('/myapp/login_get/')
        else:
            messages.error(request, 'invaliduser')
            return redirect('/myapp/login_get/')
    else:
        messages.error(request, 'not found')
        return redirect('/myapp/login_get/')


@login_required(login_url='/myapp/login_get/')
def admhome_get(request):
    return render(request,'Admin/adm_home.html')

@login_required(login_url='/myapp/login_get/')
def admviewuser_get(request):
    data= Student.objects.filter(status="pending")
    return render(request,'Admin/adm_viewuser.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def approvestu(request,id):
    Student.objects.filter(id=id).update(status='approved')
    messages.success(request, 'Approved!')
    return redirect('/myapp/admviewuser_get/#a')

@login_required(login_url='/myapp/login_get/')
def rejectstu(request,id):
    Student.objects.filter(id=id).update(status='rejected')
    messages.success(request, 'Rejected!')
    return redirect('/myapp/admviewuser_get/#a')

@login_required(login_url='/myapp/login_get/')
def logout_get(request):
    logout(request)
    messages.success(request,"Logout Successfully")
    return redirect('/myapp/login_get/')

@login_required(login_url='/myapp/login_get/')
def admviewfeedback_get(request):
    obj=Feedback.objects.all()
    return render(request,'Admin/adm_viewfeedback.html',{'data':obj})

@login_required(login_url='/myapp/login_get/')
def admviewrejecteduser_get(request):
    obj = Student.objects.filter(status="rejected")
    return render(request,'Admin/adm_viewrejectedusers.html',{'data':obj})


@login_required(login_url='/myapp/login_get/')
def admaddnote_get(request):
    return render(request,'Admin/adm_addnote.html')

@login_required(login_url='/myapp/login_get/')
def admaddnote_post(request):
    title=request.POST["title"]
    note=request.FILES["circular_file"]


    fs = FileSystemStorage()
    date = datetime.datetime.now().strftime("%Y%m%d-%H%M%S") + ".pdf"
    fs.save(date, note)
    path = fs.url(date)

    n=Notes()
    n.date=datetime.datetime.now().today()
    n.note=path
    n.title=title
    n.save()

    messages.success(request,"Circular added successfully.")
    return redirect('/myapp/viewnote_get/#a')


@login_required(login_url='/myapp/login_get/')
def viewnote_get(request):

    data = Notes.objects.all()
    return render(request, 'Admin/adm_viewaddednote.html', {'data': data})


@login_required(login_url='/myapp/login_get/')
def editnote_get(request,id):
    n=Notes.objects.get(id=id)
    return render(request,'Admin/editnote.html', {'data': n})


@login_required(login_url='/myapp/login_get/')
def dltnote_get(request,id):
    Notes.objects.get(id=id).delete()
    messages.success(request, 'Deleted!')
    return redirect('/myapp/viewnote_get/#a')



@login_required(login_url='/myapp/login_get/')
def editnote_post(request):
    title=request.POST["title"]
    note=request.FILES["note"]
    id=request.POST['id']

    if  'note' in request.FILES:

        fs=FileSystemStorage()
        date = datetime.datetime.now().strftime("%Y%m%d-%H%M%S") + ".pdf"
        fs.save(date, note)
        path = fs.url(date)


        obj=Notes.objects.get(id=id)


        obj.title=title
        obj.date = datetime.datetime.now().today()
        obj.note = path
        obj.save()
        messages.success(request,"Note Edited")
        return redirect('/myapp/viewnote_get/')





@login_required(login_url='/myapp/login_get/')
def changepass_get(request):
    return render(request,'Admin/changepassword.html')

@login_required(login_url='/myapp/login_get/')
def changepass_post(request):
    name=request.POST['username']
    p = request.POST['password']
    ps = request.POST['Confirm_password']
    user=request.user
    if user.check_password(name):
        if p==ps:
            user.set_password(p)
            user.save()
            logout(request)
            messages.success(request, 'Password Updated Successfully')
            return redirect('/myapp/login_get/')
        else:
            messages.error(request, 'Password does not match')
            return redirect('/myapp/changepass_get/')
    else:
        messages.error(request, 'Incorrect current password')
        return redirect('/myapp/changepass_get/')

@login_required(login_url='/myapp/login_get/')
def admcg_get(request):
    return render(request,'Admin/adm_careerguidance.html')



@login_required(login_url='/myapp/login_get/')
def admviewcg_get(request):
    return render(request,'Admin/adm_viewcg.html')

@login_required(login_url='/myapp/login_get/')
def admeditnote_get(request):
    return render(request,'Admin/adm_editnote.html')





@login_required(login_url='/myapp/login_get/')
def admsentry_get(request,id):
    return render(request,'Admin/adm_sentreply.html',{'data':id})


@login_required(login_url='/myapp/login_get/')
def admsentry_post(request):
    reply=request.POST['reply']
    id=request.POST['id']

    obj = Complaint.objects.get(id=id)
    obj.reply=reply
    obj.status='Replied'
    obj.save()
    messages.success(request, 'Reply sent successfully')
    return redirect('/myapp/admviewcomplaint_get/#a')


@login_required(login_url='/myapp/login_get/')
def admviewapprousers_get(request):
    obj = Student.objects.filter(status="approved")
    l = []

    for i in obj:
        c = Chat.objects.filter(FROM_ID=i.AUTHUSER.id, read="pending").count()

        l.append({
            "id": i.id,
            "name": i.name,
            "email": i.email,
            "phone": i.phone,
            "gender": i.gender,
            "photo": i.photo,
            "college": i.college,
            "department": i.department,
            "course": i.course,
            "semester": i.semester,
            "status": i.status,
            "uid": i.AUTHUSER.id,
            "count": c
        })

    return render(request,'Admin/adm_viewapprovedusers.html',{'data':l})



def adm_view_report(request, id):

    student = Student.objects.get(id=id)
    marks = Mark.objects.filter(STUDENT=student)

    # =============================
    # SKILL CALCULATION (FIXED KEYS)
    # =============================

    skill_data = {"Core": 0, "Elective": 0, "NonCore": 0}
    skill_count = {"Core": 0, "Elective": 0, "NonCore": 0}

    total_marks = 0
    total_subjects = 0

    for m in marks:
        mark = int(m.mark)

        total_marks += mark
        total_subjects += 1

        if m.type in ["Core", "Elective"]:
            skill_data[m.type] += mark
            skill_count[m.type] += 1

        elif m.type == "Non-core":
            skill_data["NonCore"] += mark
            skill_count["NonCore"] += 1

    # Calculate averages
    skill_scores = {}
    for key in skill_data:
        if skill_count[key] > 0:
            skill_scores[key] = round(skill_data[key] / skill_count[key], 2)
        else:
            skill_scores[key] = 0

    overall_score = round(total_marks / total_subjects, 2) if total_subjects > 0 else 0

    # =============================
    # GEMINI AI ANALYSIS
    # =============================

    import google.generativeai as genai
    #=============================Report=============================
    genai.configure(api_key="AIzaSyBYmooKpHKeESxHokMjauL6l0aiGkgp2nE")
    # genai.configure(api_key="AIzaSyBiogZgL_4A9kC7PKtWVs4Rx6nuONKZmAY")
    model = genai.GenerativeModel("gemini-flash-latest")

    performance_data = f"""
    Student Name: {student.name}
    Department: {student.department}
    Course: {student.course}

    Overall Score: {overall_score} / 100
    Core Subjects: {skill_scores['Core']}
    Elective Subjects: {skill_scores['Elective']}
    Non-Core Subjects: {skill_scores['NonCore']}
    """

    prompt = f"""
    A student has the following academic performance:

    {performance_data}

    Tasks:
    1. Give skill score interpretation
    2. Provide a short performance summary
    3. Mention strengths and weaknesses
    4. Suggest suitable career paths
    5. Give improvement tips (point-wise)

    Rules:
    - No bold
    - No *
    - Plain text only
    """

    try:
        response = model.generate_content(prompt)
        ai_guidance = response.text
    except:
        ai_guidance = "AI analysis not available"

    return render(request, "Admin/student_report.html", {
        "student": student,
        "overall_score": overall_score,
        "skill_scores": skill_scores,
        "ai_guidance": ai_guidance
    })
@login_required(login_url='/myapp/login_get/')
def admviewaddnotes_get(request):
    data=Notes.objects.all()
    return render(request,'Admin/adm_viewaddednote.html',{'data':data})


@login_required(login_url='/myapp/login_get/')
def admviewcomplaint_get(request):
    obj=Complaint.objects.all()
    return render(request,'Admin/adm_viewcomplaint.html',{'data':obj})


@login_required(login_url='/myapp/login_get/')
def admaddqn_get(request,id):
    data=QnCategory.objects.get(id=id)
    request.session['qn_catid']=id
    return render(request,'Admin/adm_addqn.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def admaddqn_post(request):
    id=request.POST['id']
    question=request.POST['question']
    option1=request.POST['option1']
    option2=request.POST['option2']
    option3=request.POST['option3']
    option4=request.POST['option4']

    # questions_list = [
    #           {
    #             "question": "Which subjects or topics do you enjoy learning the most?",
    #             "option1": "Science & Technology",
    #             "option2": "Programming / Computers",
    #             "option3": "Data & Analytics",
    #             "option4": "Artificial Intelligence"
    #           },
    #           {
    #             "question": "What type of tasks do you enjoy the most?",
    #             "option1": "Problem-solving",
    #             "option2": "Coding and debugging",
    #             "option3": "Designing algorithms",
    #             "option4": "Working on real-world projects"
    #           },
    #           {
    #             "question": "If you could learn a new skill instantly, what would it be?",
    #             "option1": "Advanced programming languages",
    #             "option2": "Machine Learning / AI",
    #             "option3": "Data analysis",
    #             "option4": "Cloud computing"
    #           },
    #           {
    #             "question": "Which career fields interest you the most?",
    #             "option1": "Software Engineering",
    #             "option2": "Data Science / AI",
    #             "option3": "Cybersecurity",
    #             "option4": "Research & Higher Studies"
    #           },
    #           {
    #             "question": "Which type of project do you enjoy the most?",
    #             "option1": "Technical / Coding projects",
    #             "option2": "Research-based projects",
    #             "option3": "Data-driven projects",
    #             "option4": "Team-based software projects"
    #           },
    #           {
    #             "question": "What content do you mostly read or watch online?",
    #             "option1": "Tech & programming tutorials",
    #             "option2": "AI / ML content",
    #             "option3": "Competitive coding content",
    #             "option4": "Career guidance in tech"
    #           },
    #           {
    #             "question": "Which topics do you often help your friends with?",
    #             "option1": "Programming concepts",
    #             "option2": "Logical reasoning",
    #             "option3": "Debugging code",
    #             "option4": "Understanding technical subjects"
    #           },
    #           {
    #             "question": "Which tools or software are you most comfortable with?",
    #             "option1": "Coding tools (VS Code, GitHub)",
    #             "option2": "Data tools (Python, Excel, Power BI)",
    #             "option3": "Database tools",
    #             "option4": "Cloud platforms"
    #           },
    #           {
    #             "question": "Which technologies are you most interested in learning?",
    #             "option1": "Artificial Intelligence / Machine Learning",
    #             "option2": "Web development",
    #             "option3": "Mobile application development",
    #             "option4": "Cloud computing"
    #           },
    #           {
    #             "question": "What type of work environment do you prefer?",
    #             "option1": "Technology-focused environment",
    #             "option2": "Individual problem-solving",
    #             "option3": "Innovation-driven teams",
    #             "option4": "Research-oriented setup"
    #           }
    #         ]

    # questions_list = [
    #
    #     # -------------------------------
    #     # 1. AREA OF INTEREST QUESTIONS
    #     # -------------------------------
    #     {
    #         "question": "Which subjects or topics do you enjoy learning the most?",
    #         "option1": "Science & Technology",
    #         "option2": "Arts & Humanities",
    #         "option3": "Business & Management",
    #         "option4": "Programming / Computers",
    #     },
    #
    #     {
    #         "question": "What type of tasks do you enjoy the most?",
    #         "option1": "Problem-solving",
    #         "option2": "Creative work",
    #         "option3": "Organizing & planning",
    #         "option4": "Working with people",
    #     },
    #     {
    #         "question": "Which activities make you feel confident and motivated?",
    #         "option1": "Presenting or explaining ideas",
    #         "option2": "Solving difficult questions",
    #         "option3": "Designing/creating something",
    #         "option4": "Working in groups",
    #     },
    #     {
    #         "question": "If you could learn a new skill instantly, what would it be?",
    #         "option1": "Coding",
    #         "option2": "Designing",
    #         "option3": "Communication / Public Speaking",
    #         "option4": "Data analysis / Research",
    #     },
    #     {
    #         "question": "Which career fields interest you the most?",
    #         "option1": "Engineering & Technology",
    #         "option2": "Arts & Design",
    #         "option3": "Business & Finance",
    #         "option4": "Healthcare",
    #     },
    #     {
    #         "question": "Which type of project do you enjoy the most?",
    #         "option1": "Technical / Coding projects",
    #         "option2": "Creative / Design projects",
    #         "option3": "Research-based projects",
    #         "option4": "Team-based projects",
    #     },
    #
    #     {
    #         "question": "Which extracurricular activities do you like?",
    #         "option1": "Sports",
    #         "option2": "Arts / Music",
    #         "option3": "Tech clubs",
    #         "option4": "Volunteering",
    #     },
    #     {
    #         "question": "What content do you mostly read/watch online?",
    #         "option1": "Tech & Science content",
    #         "option2": "Creative content (art, music, fashion)",
    #         "option3": "Business & productivity",
    #         "option4": "Self-improvement",
    #     },
    #     {
    #         "question": "Which topics do you often help your friends with?",
    #         "option1": "Math / Logic",
    #         "option2": "Creative tasks",
    #         "option3": "Communication / English",
    #         "option4": "Leadership / Organizing",
    #     },
    #     {
    #         "question": "What type of work environment do you prefer?",
    #         "option1": "Individual work",
    #         "option2": "Teamwork",
    #         "option3": "Technology-focused",
    #         "option4": "Leadership-based tasks",
    #     },
    #
    #     # -------------------------------
    #     # 2. WEAKNESS IDENTIFICATION
    #     # -------------------------------
    #     {
    #         "question": "Which subjects do you find most difficult?",
    #         "option1": "Math / Logic",
    #         "option2": "Science",
    #         "option3": "Coding / Technical subjects",
    #         "option4": "Theory-heavy subjects",
    #     },
    #     {
    #         "question": "Which tasks do you usually try to avoid?",
    #         "option1": "Public speaking",
    #         "option2": "Coding",
    #         "option3": "Writing long answers",
    #         "option4": "Group work",
    #     },
    #     {
    #         "question": "What type of difficulty do you face often?",
    #         "option1": "Understanding concepts",
    #         "option2": "Applying concepts",
    #         "option3": "Managing time",
    #         "option4": "Staying consistent",
    #     },
    #     {
    #         "question": "What kind of feedback do you often receive?",
    #         "option1": "Need to improve communication",
    #         "option2": "Need to improve technical skills",
    #         "option3": "Need to be more disciplined",
    #         "option4": "Need to participate actively",
    #     },
    #     {
    #         "question": "What skill do you wish to improve?",
    #         "option1": "Technical skills",
    #         "option2": "Creativity",
    #         "option3": "Communication",
    #         "option4": "Time management",
    #     },
    #     {
    #         "question": "What distracts you most while studying?",
    #         "option1": "Mobile/social media",
    #         "option2": "Background noise",
    #         "option3": "Lack of interest",
    #         "option4": "Overthinking",
    #     },
    #     {
    #         "question": "Which part of group projects is challenging for you?",
    #         "option1": "Taking leadership",
    #         "option2": "Completing tasks on time",
    #         "option3": "Communicating with team",
    #         "option4": "Technical execution",
    #     },
    #     {
    #         "question": "Which type of work feels the toughest?",
    #         "option1": "Technical tasks",
    #         "option2": "Creative work",
    #         "option3": "Writing or communication",
    #         "option4": "Planning & organizing",
    #     },
    #     {
    #         "question": "Which type of mistake do you make most often?",
    #         "option1": "Calculation mistakes",
    #         "option2": "Conceptual mistakes",
    #         "option3": "Communication/grammar errors",
    #         "option4": "Rushing through tasks",
    #     },
    #     {
    #         "question": "How do you handle failure?",
    #         "option1": "I get demotivated",
    #         "option2": "I try again but slowly",
    #         "option3": "I take feedback positively",
    #         "option4": "I immediately look for solutions",
    #     },
    #
    #     # -------------------------------
    #     # 3. SKILL GAP ANALYSIS
    #     # -------------------------------
    #     {
    #         "question": "What career are you aiming for?",
    #         "option1": "Software / Tech",
    #         "option2": "Design / Creativity",
    #         "option3": "Business & Management",
    #         "option4": "Research / Higher studies",
    #     },
    #     {
    #         "question": "What skills does your career require the most?",
    #         "option1": "Technical skills",
    #         "option2": "Creativity",
    #         "option3": "Communication",
    #         "option4": "Problem-solving",
    #     },
    #     {
    #         "question": "What skills do you already have?",
    #         "option1": "Strong technical knowledge",
    #         "option2": "Good communication",
    #         "option3": "Good creativity",
    #         "option4": "Strong analytical ability",
    #     },
    #     {
    #         "question": "Which skills do you want to improve?",
    #         "option1": "Technical/coding",
    #         "option2": "Soft skills",
    #         "option3": "Creativity/design",
    #         "option4": "Logical reasoning",
    #     },
    #     {
    #         "question": "Have you taken any courses related to your career goal?",
    #         "option1": "Yes, multiple",
    #         "option2": "Yes, only a few",
    #         "option3": "Planning to take soon",
    #         "option4": "No",
    #     },
    #     {
    #         "question": "Which new skills do you want to learn?",
    #         "option1": "Programming",
    #         "option2": "Design tools",
    #         "option3": "Public speaking",
    #         "option4": "Business skills",
    #     },
    #     {
    #         "question": "Which tools or software are you familiar with?",
    #         "option1": "MS Office / Google Workspace",
    #         "option2": "Coding tools (VS Code, GitHub)",
    #         "option3": "Design software (Figma, Canva)",
    #         "option4": "Data tools (Excel, Power BI, Python)",
    #     },
    #     {
    #         "question": "Which technologies are you interested in learning?",
    #         "option1": "AI / ML",
    #         "option2": "Web development",
    #         "option3": "Cloud computing",
    #         "option4": "Mobile app development",
    #     },
    #     {
    #         "question": "What practical experience do you have?",
    #         "option1": "Projects",
    #         "option2": "Internships",
    #         "option3": "Course certifications",
    #         "option4": "None yet",
    #     },
    #     {
    #         "question": "What support would help you grow?",
    #         "option1": "Mentorship",
    #         "option2": "Online courses",
    #         "option3": "Better study resources",
    #         "option4": "Project opportunities",
    #     },
    #
    #     # -------------------------------
    #     # 4. SELF-REFLECTION BEHAVIORAL QUESTIONS
    #     # -------------------------------
    #     {
    #         "question": "What motivates you the most?",
    #         "option1": "Achieving goals",
    #         "option2": "Recognition",
    #         "option3": "Curiosity to learn",
    #         "option4": "Helping others",
    #     },
    #     {
    #         "question": "Do you like taking leadership roles?",
    #         "option1": "Yes, always",
    #         "option2": "Sometimes",
    #         "option3": "Rarely",
    #         "option4": "No",
    #     },
    #     {
    #         "question": "What work environment suits you best?",
    #         "option1": "Structured",
    #         "option2": "Flexible",
    #         "option3": "Fast-paced",
    #         "option4": "Collaborative",
    #     },
    #     {
    #         "question": "What accomplishment are you most proud of?",
    #         "option1": "Academic achievements",
    #         "option2": "Projects",
    #         "option3": "Positions of responsibility",
    #         "option4": "Personal growth",
    #     },
    #     {
    #         "question": "What is your biggest 2-year goal?",
    #         "option1": "Getting a job",
    #         "option2": "Learning new skills",
    #         "option3": "Higher studies",
    #         "option4": "Building strong projects",
    #     },
    #     {
    #         "question": "How do you usually start a new project?",
    #         "option1": "Plan everything first",
    #         "option2": "Start working immediately",
    #         "option3": "Look for examples online",
    #         "option4": "Discuss with friends"
    #     },
    #     {
    #         "question": "What motivates you to finish assignments on time?",
    #         "option1": "Deadlines",
    #         "option2": "Personal interest",
    #         "option3": "Grades",
    #         "option4": "Teacher/parent pressure"
    #     },
    #     {
    #         "question": "What type of class activities help you learn best?",
    #         "option1": "Hands-on activities",
    #         "option2": "Visual explanations",
    #         "option3": "Group discussions",
    #         "option4": "Reading materials"
    #     },
    #     {
    #         "question": "Which study method works best for you?",
    #         "option1": "Summarizing notes",
    #         "option2": "Watching videos",
    #         "option3": "Solving practice questions",
    #         "option4": "Teaching others"
    #     },
    #     {
    #         "question": "How do you react to long-term assignments?",
    #         "option1": "Start early",
    #         "option2": "Work little by little",
    #         "option3": "Do it close to deadline",
    #         "option4": "Forget about it sometimes"
    #     },
    #     {
    #         "question": "What skill helps you complete tasks efficiently?",
    #         "option1": "Time management",
    #         "option2": "Critical thinking",
    #         "option3": "Creativity",
    #         "option4": "Team coordination"
    #     },
    #     {
    #         "question": "Which study environment helps you focus best?",
    #         "option1": "Quiet room",
    #         "option2": "Library",
    #         "option3": "Coffee shop",
    #         "option4": "Group study rooms"
    #     },
    #     {
    #         "question": "What distracts you the most during online classes?",
    #         "option1": "Notifications",
    #         "option2": "Multitasking",
    #         "option3": "Background noise",
    #         "option4": "Lack of interest"
    #     },
    #     {
    #         "question": "How do you approach new technologies?",
    #         "option1": "Learn quickly",
    #         "option2": "Learn slowly but steadily",
    #         "option3": "Need guidance",
    #         "option4": "Avoid unless necessary"
    #     },
    #     {
    #         "question": "What is your strongest soft skill?",
    #         "option1": "Communication",
    #         "option2": "Teamwork",
    #         "option3": "Leadership",
    #         "option4": "Adaptability"
    #     },
    #     {
    #         "question": "What is your biggest academic challenge?",
    #         "option1": "Understanding concepts",
    #         "option2": "Remembering content",
    #         "option3": "Applying knowledge",
    #         "option4": "Staying consistent"
    #     },
    #     {
    #         "question": "How do you respond to constructive criticism?",
    #         "option1": "Accept and improve",
    #         "option2": "Feel discouraged",
    #         "option3": "Ignore it",
    #         "option4": "Need time to accept"
    #     },
    #     {
    #         "question": "How do you choose elective subjects?",
    #         "option1": "Interest",
    #         "option2": "Career goals",
    #         "option3": "Difficulty level",
    #         "option4": "Friends’ choices"
    #     },
    #     {
    #         "question": "Which learning tool do you prefer?",
    #         "option1": "Textbooks",
    #         "option2": "Online courses",
    #         "option3": "Interactive apps",
    #         "option4": "Group learning"
    #     },
    #     {
    #         "question": "How comfortable are you solving analytical questions?",
    #         "option1": "Very confident",
    #         "option2": "Average",
    #         "option3": "Slightly difficult",
    #         "option4": "Very difficult"
    #     },
    #     {
    #         "question": "Which area do you want to improve for better academic performance?",
    #         "option1": "Memory power",
    #         "option2": "Concept understanding",
    #         "option3": "Discipline",
    #         "option4": "Time management"
    #     },
    #     {
    #         "question": "How do you handle multitasking?",
    #         "option1": "Very well",
    #         "option2": "Moderately well",
    #         "option3": "Sometimes confused",
    #         "option4": "Prefer one task at a time"
    #     },
    #     {
    #         "question": "How often do you set academic goals?",
    #         "option1": "Always",
    #         "option2": "Sometimes",
    #         "option3": "Rarely",
    #         "option4": "Never"
    #     },
    #     {
    #         "question": "Which exam preparation technique works best for you?",
    #         "option1": "Revision notes",
    #         "option2": "Sample papers",
    #         "option3": "Group study",
    #         "option4": "Long study hours"
    #     },
    #     {
    #         "question": "What is the biggest barrier to your learning?",
    #         "option1": "Lack of interest",
    #         "option2": "Difficulty understanding",
    #         "option3": "Time management",
    #         "option4": "Distractions"
    #     },
    #     {
    #         "question": "Which type of project grades do you score highest in?",
    #         "option1": "Technical projects",
    #         "option2": "Creative projects",
    #         "option3": "Research projects",
    #         "option4": "Group projects"
    #     },
    #     {
    #         "question": "How do you prefer to receive feedback?",
    #         "option1": "In detail",
    #         "option2": "Short and direct",
    #         "option3": "Through written notes",
    #         "option4": "Through discussion"
    #     },
    #     {
    #         "question": "What is your biggest strength in academics?",
    #         "option1": "Critical thinking",
    #         "option2": "Fast learning",
    #         "option3": "Creativity",
    #         "option4": "Consistency"
    #     },
    #     {
    #         "question": "How confident are you in your long-term career planning?",
    #         "option1": "Very confident",
    #         "option2": "Somewhat confident",
    #         "option3": "Not sure",
    #         "option4": "No idea yet"
    #     },
    #     {
    #         "question": "Which type of guidance do you find most helpful?",
    #         "option1": "Mentorship",
    #         "option2": "Workshops",
    #         "option3": "Online tutorials",
    #         "option4": "Study groups"
    #     },
    #     {
    #         "question": "What helps you understand difficult concepts?",
    #         "option1": "Examples",
    #         "option2": "Diagrams",
    #         "option3": "Explaining to others",
    #         "option4": "Practice questions"
    #     },
    #     {
    #         "question": "How do you act in group discussions?",
    #         "option1": "Lead the conversation",
    #         "option2": "Share ideas confidently",
    #         "option3": "Speak when needed",
    #         "option4": "Stay quiet"
    #     },
    #     {
    #         "question": "What is your biggest fear in academics?",
    #         "option1": "Failure",
    #         "option2": "Public speaking",
    #         "option3": "Tough exams",
    #         "option4": "Not meeting expectations"
    #     },
    #     {
    #         "question": "How do you measure your academic progress?",
    #         "option1": "Marks",
    #         "option2": "Understanding level",
    #         "option3": "Teacher feedback",
    #         "option4": "Self-reflection"
    #     },
    #     {
    #         "question": "What motivates you to achieve career goals?",
    #         "option1": "Family",
    #         "option2": "Self-improvement",
    #         "option3": "Future lifestyle",
    #         "option4": "Competition"
    #     },
    #
    #
    #     {
    #         "question": "How do you prefer to start a new project?",
    #         "option1": "Planning everything first",
    #         "option2": "Jumping directly into execution",
    #         "option3": "Seeking guidance",
    #         "option4": "Researching examples"
    #     },
    #     {
    #         "question": "Which study pattern describes you best?",
    #         "option1": "Consistent daily learner",
    #         "option2": "Last-minute learner",
    #         "option3": "Group study learner",
    #         "option4": "Topic-based strategic learner"
    #     },
    #     {
    #         "question": "What motivates you to choose a career?",
    #         "option1": "Passion",
    #         "option2": "Salary",
    #         "option3": "Job stability",
    #         "option4": "Growth opportunities"
    #     },
    #     {
    #         "question": "Which skill do you struggle with the most?",
    #         "option1": "Time management",
    #         "option2": "Technical skills",
    #         "option3": "Communication",
    #         "option4": "Creative thinking"
    #     },
    #     {
    #         "question": "How do you prefer to receive feedback?",
    #         "option1": "Direct & honest",
    #         "option2": "Constructive & detailed",
    #         "option3": "Written feedback",
    #         "option4": "One-on-one discussion"
    #     },
    #     {
    #         "question": "What defines your productivity the most?",
    #         "option1": "Time of day",
    #         "option2": "Environment",
    #         "option3": "Personal interest",
    #         "option4": "External deadlines"
    #     },
    #     {
    #         "question": "Which type of problem-solving strategy do you use?",
    #         "option1": "Logical approach",
    #         "option2": "Creative approach",
    #         "option3": "Trial and error",
    #         "option4": "Asking others"
    #     },
    #     {
    #         "question": "Which area do you want to improve academically?",
    #         "option1": "Exam performance",
    #         "option2": "Assignments",
    #         "option3": "Consistency",
    #         "option4": "Understanding tough subjects"
    #     },
    #     {
    #         "question": "How do you respond to challenging tasks?",
    #         "option1": "Take them as opportunities",
    #         "option2": "Feel stressed",
    #         "option3": "Ask for help",
    #         "option4": "Postpone them"
    #     },
    #     {
    #         "question": "Which skill do you think is essential for success?",
    #         "option1": "Communication",
    #         "option2": "Logical reasoning",
    #         "option3": "Creativity",
    #         "option4": "Leadership"
    #     },
    #     {
    #         "question": "Which study tool do you use the most?",
    #         "option1": "Notes",
    #         "option2": "Videos",
    #         "option3": "Books",
    #         "option4": "Online resources"
    #     },
    #     {
    #         "question": "How do you handle group disagreements?",
    #         "option1": "Find compromise",
    #         "option2": "Stay quiet",
    #         "option3": "Take leadership",
    #         "option4": "Escalate to teacher"
    #     },
    #     {
    #         "question": "Which style of communication suits you best?",
    #         "option1": "Formal",
    #         "option2": "Casual",
    #         "option3": "Direct",
    #         "option4": "Reserved"
    #     },
    #     {
    #         "question": "What distracts you the most during group work?",
    #         "option1": "Noise",
    #         "option2": "Lack of clarity",
    #         "option3": "Different opinions",
    #         "option4": "Slow pace"
    #     },
    #     {
    #         "question": "What’s your preferred learning pace?",
    #         "option1": "Slow and thorough",
    #         "option2": "Fast and focused",
    #         "option3": "Flexible",
    #         "option4": "Depends on interest"
    #     },
    #     {
    #         "question": "Which type of assessment do you perform best in?",
    #         "option1": "MCQs",
    #         "option2": "Written answers",
    #         "option3": "Presentations",
    #         "option4": "Practical exams"
    #     },
    #     {
    #         "question": "How do you choose what to study first?",
    #         "option1": "Difficult subjects",
    #         "option2": "Easy subjects",
    #         "option3": "Exams near",
    #         "option4": "Randomly"
    #     },
    #     {
    #         "question": "Which personality trait defines you the most?",
    #         "option1": "Curious",
    #         "option2": "Disciplined",
    #         "option3": "Creative",
    #         "option4": "Analytical"
    #     },
    #     {
    #         "question": "What is your biggest challenge in teamwork?",
    #         "option1": "Communication",
    #         "option2": "Participation",
    #         "option3": "Time alignment",
    #         "option4": "Understanding roles"
    #     },
    #     {
    #         "question": "Which domain do you want to explore more?",
    #         "option1": "AI and ML",
    #         "option2": "Business analytics",
    #         "option3": "UI/UX design",
    #         "option4": "Cybersecurity"
    #     },
    #     {
    #         "question": "How do you react when you don’t understand a concept?",
    #         "option1": "Google it",
    #         "option2": "Ask a friend",
    #         "option3": "Watch videos",
    #         "option4": "Ignore and move on"
    #     },
    #     {
    #         "question": "Which leadership style do you follow?",
    #         "option1": "Democratic",
    #         "option2": "Autocratic",
    #         "option3": "Supportive",
    #         "option4": "Observational"
    #     },
    #     {
    #         "question": "What’s your preferred career preparation method?",
    #         "option1": "Online courses",
    #         "option2": "Hands-on projects",
    #         "option3": "Internships",
    #         "option4": "Books"
    #     },
    #     {
    #         "question": "What keeps you focused during study sessions?",
    #         "option1": "Silence",
    #         "option2": "Background music",
    #         "option3": "Group study",
    #         "option4": "Short breaks"
    #     },
    #     {
    #         "question": "Which type of deadlines do you handle best?",
    #         "option1": "Short deadlines",
    #         "option2": "Long deadlines",
    #         "option3": "Flexible deadlines",
    #         "option4": "Structured deadlines"
    #     },
    #     {
    #         "question": "How do you feel about long-term planning?",
    #         "option1": "Enjoy it",
    #         "option2": "Avoid it",
    #         "option3": "Do it occasionally",
    #         "option4": "Get confused by it"
    #     },
    #     {
    #         "question": "What kind of projects do you struggle with?",
    #         "option1": "Technical",
    #         "option2": "Creative",
    #         "option3": "Research-based",
    #         "option4": "Team-based"
    #     },
    #     {
    #         "question": "Which type of innovation interests you the most?",
    #         "option1": "Technology",
    #         "option2": "Social innovations",
    #         "option3": "Business ideas",
    #         "option4": "Creative arts"
    #     },
    #     {
    #         "question": "How often do you take initiatives in class?",
    #         "option1": "Regularly",
    #         "option2": "Sometimes",
    #         "option3": "Rarely",
    #         "option4": "Only when required"
    #     },
    #     {
    #         "question": "Which type of digital skill do you want to improve?",
    #         "option1": "Data skills",
    #         "option2": "Design tools",
    #         "option3": "Programming",
    #         "option4": "Communication tools"
    #     },
    #     {
    #         "question": "How do you feel about public speaking?",
    #         "option1": "Confident",
    #         "option2": "Average",
    #         "option3": "Nervous",
    #         "option4": "Avoid"
    #     },
    #     {
    #         "question": "Which type of courses excite you the most?",
    #         "option1": "Skill-based",
    #         "option2": "Technical",
    #         "option3": "Creative",
    #         "option4": "Business"
    #     },
    #     {
    #         "question": "How do you evaluate your own performance?",
    #         "option1": "Based on results",
    #         "option2": "Based on effort",
    #         "option3": "Based on feedback",
    #         "option4": "Based on comparison"
    #     },
    #     {
    #         "question": "What motivates you to finish assignments?",
    #         "option1": "Deadlines",
    #         "option2": "Interest",
    #         "option3": "Grades",
    #         "option4": "Guidance from teacher"
    #     },
    #     {
    #         "question": "Which area do you want to build your portfolio in?",
    #         "option1": "Projects",
    #         "option2": "Internships",
    #         "option3": "Design work",
    #         "option4": "Certifications"
    #     },
    #     {
    #         "question": "How do you deal with academic stress?",
    #         "option1": "Breaks",
    #         "option2": "Talking to friends",
    #         "option3": "Studying more",
    #         "option4": "Avoiding tasks"
    #     },
    #     {
    #         "question": "Which method helps you remember information?",
    #         "option1": "Revision",
    #         "option2": "Teaching others",
    #         "option3": "Practice questions",
    #         "option4": "Mind maps"
    #     },
    #     {
    #         "question": "What kind of academic support do you prefer?",
    #         "option1": "One-on-one help",
    #         "option2": "Group sessions",
    #         "option3": "Online videos",
    #         "option4": "Notes and materials"
    #     },
    #     {
    #         "question": "Which area do you think defines future careers?",
    #         "option1": "AI",
    #         "option2": "Business",
    #         "option3": "Healthcare",
    #         "option4": "Creative industries"
    #     },
    #     {
    #         "question": "How do you act during group discussions?",
    #         "option1": "Lead",
    #         "option2": "Contribute actively",
    #         "option3": "Listen mostly",
    #         "option4": "Speak only when asked"
    #     },
    #     {
    #         "question": "What is your long-term career priority?",
    #         "option1": "Skill-building",
    #         "option2": "High salary",
    #         "option3": "Work-life balance",
    #         "option4": "Job satisfaction"
    #     },
    #     {
    #         "question": "What type of tasks do you complete fastest?",
    #         "option1": "Logical tasks",
    #         "option2": "Creative tasks",
    #         "option3": "Writing tasks",
    #         "option4": "Technical tasks"
    #     },
    #     {
    #         "question": "How strong are your analytical skills?",
    #         "option1": "Very strong",
    #         "option2": "Moderate",
    #         "option3": "Improving",
    #         "option4": "Need development"
    #     },
    #     {
    #         "question": "Which factor influences your career choice most?",
    #         "option1": "Interest",
    #         "option2": "Family",
    #         "option3": "Market demand",
    #         "option4": "Academic strengths"
    #     },
    #     {
    #         "question": "What kind of workplace culture do you prefer?",
    #         "option1": "Structured",
    #         "option2": "Flexible",
    #         "option3": "Innovative",
    #         "option4": "Collaborative"
    #     },
    #     {
    #         "question": "Which type of extracurricular activity motivates you?",
    #         "option1": "Technical clubs",
    #         "option2": "Sports",
    #         "option3": "Arts",
    #         "option4": "Community service"
    #     },
    #     {
    #         "question": "How well do you handle multitasking?",
    #         "option1": "Very well",
    #         "option2": "Moderately",
    #         "option3": "Not much",
    #         "option4": "Avoid multitasking"
    #     },
    #     {
    #         "question": "What do you prioritize while working?",
    #         "option1": "Quality",
    #         "option2": "Speed",
    #         "option3": "Team harmony",
    #         "option4": "Innovation"
    #     },
    #     {
    #         "question": "How willing are you to learn new technologies?",
    #         "option1": "Very willing",
    #         "option2": "Willing",
    #         "option3": "Neutral",
    #         "option4": "Not interested"
    #     },
    #     {
    #         "question": "Which role suits you best in a project?",
    #         "option1": "Leader",
    #         "option2": "Researcher",
    #         "option3": "Designer",
    #         "option4": "Executor"
    #     },
    #
    #
    # ]
    # for item in questions_list:
    #     Question.objects.create(
    #         date=datetime.datetime.now(),
    #         question=item["question"],
    #         option1=item["option1"],
    #         option2=item["option2"],
    #         option3=item["option3"],
    #         option4=item["option4"],
    #         QUESTIONCAT=QnCategory.objects.get(id=id)
    #
    #     )
    messages.success(request, 'Question added successfully')

    obj=Question()
    obj.date=datetime.datetime.now()
    obj.question=question
    obj.QUESTIONCAT=QnCategory.objects.get(id=id)
    obj.option1=option1
    obj.option2=option2
    obj.option3=option3
    obj.option4=option4
    obj.save()
    return redirect(f"/myapp/admaddqn_get/{request.session['qn_catid']}#a")


@login_required(login_url='/myapp/login_get/')
def admeditqn_get(request,id):
    data=Question.objects.get(id=id)
    return render(request,'Admin/adm_editqn.html',{'data': data})


@login_required(login_url='/myapp/login_get/')
def admeditqn_post(request):
    q=request.POST['question']
    option1 = request.POST['option1']
    option2 = request.POST['option2']
    option3 = request.POST['option3']
    option4 = request.POST['option4']
    id=request.POST['id']

    obj=Question.objects.get(id=id)
    obj.question = q
    obj.option1 = option1
    obj.option2 = option2
    obj.option3 = option3
    obj.option4 = option4
    obj.save()
    messages.success(request, 'Edited Successfully')
    return redirect(f"/myapp/admviewqn_get/{request.session['qn_catid']}")


@login_required(login_url='/myapp/login_get/')
def admdelete_qn(request,id):
    Question.objects.get(id=id).delete()
    messages.success(request, 'Deleted successfully')
    return redirect(f"/myapp/admviewqn_get/{request.session['qn_catid']}")

@login_required(login_url='/myapp/login_get/')
def admviewqn_get(request,id):
    data=Question.objects.filter(QUESTIONCAT_id=id)
    return render(request,'Admin/adm_viewqn.html',{'data':data})



#===========Student====================
def stusignup_get(request):
    return render(request,'student/signup.html')

def stusignup_post(request):
    name=request.POST['name']
    gender=request.POST['gender']
    email=request.POST['email']
    phone=request.POST['phone']
    college=request.POST['college']
    department=request.POST['department']
    course=request.POST['course']
    semester=request.POST['semester']
    photo=request.FILES['photo']
    password=request.POST['password']
    confirmPassword=request.POST['confirmPassword']

    if User.objects.filter(username=email).exists():
        messages.error(request,'Email already exists')
        return redirect('/myapp/stusignup_get/')
    elif password==confirmPassword:
        fs=FileSystemStorage()
        date=datetime.datetime.now().strftime("%Y%m%d-%H%M%S")+".jpeg"
        fs.save(date,photo)
        path=fs.url(date)
        user =User.objects.create(username=email,password=make_password(password))
        user.groups.add(Group.objects.get(name='Student'))
        user.save()

        s=Student()
        s.name=name
        s.email=email
        s.phone=phone
        s.gender=gender
        s.photo=path
        s.college=college
        s.department=department
        s.course=course
        s.semester=semester
        s.AUTHUSER=user
        s.save()

        messages.success(request,'Registered Successfully')
        return redirect('/myapp/login_get/')
    else:
        messages.warning(request,'Password Mismatch')
        return redirect('/myapp/stusignup_get/')




@login_required(login_url='/myapp/login_get/')

def stuhome_get(request):
    count=Chat.objects.filter(FROM_ID=1,TO_ID=request.user,read="pending").count()
    return render(request,'student/stuhome.html',{'count':count})

@login_required(login_url='/myapp/login_get/')
def stureport_get(request):
    count=Chat.objects.filter(FROM_ID=1,TO_ID=request.user,read="pending").count()
    return render(request, 'student/stureports.html',{'count':count})

@login_required(login_url='/myapp/login_get/')
def stufeedback_get(request):
    count=Chat.objects.filter(FROM_ID=1,TO_ID=request.user,read="pending").count()
    return render(request, 'student/stufeedback.html',{'count':count})
def stufeedback_post(request):
    feedback=request.POST['feedback']

    f=Feedback()
    from datetime import datetime
    f.date=datetime.now().today()
    f.feedback=feedback
    f.STUDENT=Student.objects.get(AUTHUSER_id=request.user.id)
    f.save()
    # messages.success(request, 'Feedback sent successfully')
    return HttpResponse('''<script>alert("Feedback sent successfully.");window.location='/myapp/stufeedback_get/#abc'</script>''')
    # return redirect('/myapp/stufeedback_get/#abc')

@login_required(login_url='/myapp/login_get/')
def stucomplaint_get(request):
    count=Chat.objects.filter(FROM_ID=1,TO_ID=request.user,read="pending").count()

    return render(request, 'student/stucomplaint.html',{'count':count})

@login_required(login_url='/myapp/login_get/')
def stucomplaint_post(request):
    complaint=request.POST['complaint']
    f=Complaint()
    from datetime import datetime
    f.date=datetime.now().today()
    f.complaint=complaint
    f.reply='pending'
    f.status='pending'
    f.STUDENT=Student.objects.get(AUTHUSER_id=request.user.id)
    f.save()
    messages.success(request, 'Complaint sent successfully')
    return redirect('/myapp/stuhome_get/')

@login_required(login_url='/myapp/login_get/')
def stuviewreply_get(request):
    count=Chat.objects.filter(FROM_ID=1,TO_ID=request.user,read="pending").count()
    data=Complaint.objects.filter(STUDENT__AUTHUSER_id=request.user.id)
    return render(request,'student/stucomplaintnrply.html',{'data':data,'count':count})

@login_required(login_url='/myapp/login_get/')
def stuuploadacademic_get(request):
    return render(request,'student/stuuploadacademic.html')

@login_required(login_url='/myapp/login_get/')
def stuuploadacademic_post(request):
    marks=request.POST['marks']
    attendance=request.POST['attendance']
    courseeng=request.POST['courseeng']

    a=Academic()
    a.marks=marks
    a.attendance=attendance
    a.courseeng=courseeng
    a.STUDENT = Student.objects.get(AUTHUSER_id=request.user.id)
    a.save()
    messages.success(request, 'Details uploaded')
    return redirect('/myapp/stuhome_get/')

@login_required(login_url='/myapp/login_get/')
def stumanageprofile_get(request):
    count=Chat.objects.filter(FROM_ID=1,TO_ID=request.user,read="pending").count()
    data=Student.objects.get(AUTHUSER=request.user)
    return render(request,'student/stumanageprofile.html',{'data':data,'count':count})


@login_required(login_url='/myapp/login_get/')
def stueditprofile_get(request):
    count=Chat.objects.filter(FROM_ID=1,TO_ID=request.user,read="pending").count()
    s = Student.objects.get(AUTHUSER=request.user)
    return render(request,'student/stueditprofile.html',{"data":s,'count':count})

@login_required(login_url='/myapp/login_get/')
def stueditprofile_post(request):
    name=request.POST['name']
    gender=request.POST['gender']
    phone=request.POST['phone']
    college=request.POST['college']
    department=request.POST['department']
    course=request.POST['course']
    semester=request.POST['semester']




    s = Student.objects.get(AUTHUSER=request.user)
    if 'photo' in request.FILES:

        photo=request.FILES['photo']
        fs=FileSystemStorage()
        date=datetime.datetime.now().strftime("%Y%m%d-%H%M%S")+".jpeg"
        fs.save(date,photo)
        path=fs.url(date)
        s.photo = path
        s.save()


    s.name=name
    s.phone=phone
    s.gender=gender
    s.college=college
    s.department=department
    s.course=course
    s.semester=semester
    s.save()

    messages.success(request,'Edited Successfully')
    return redirect('/myapp/stumanageprofile_get/')


@login_required(login_url='/myapp/login_get/')
def stuviewnote_get(request):
    count=Chat.objects.filter(FROM_ID=1,TO_ID=request.user,read="pending").count()
    data=Notes.objects.all()
    return render(request,'student/stuviewnote.html',{'count':count,'data':data})

@login_required(login_url='/myapp/login_get/')
def stdviewqn_get(request):
    count=Chat.objects.filter(FROM_ID=1,TO_ID=request.user,read="pending").count()
    data=Answer.objects.filter(STUDENT__AUTHUSER=request.user)
    return render(request,'student/stdviewqstion.html',{'data':data,'count':count})




@login_required(login_url='/myapp/login_get/')
def chat1(request):
    request.session["userid"] = 1
    cid = str(request.session["userid"])
    request.session["new"] = cid
    qry = User.objects.get(id=1)
    Chat.objects.filter(FROM_ID=1,TO_ID=request.user).update(read="read")


    return render(request, "student/StudentChat.html", {'name': qry.first_name,'photo':"/static/admin.png", 'toid': cid})


@login_required(login_url='/myapp/login_get/')
def chat_view(request):
    fromid = request.user.id
    toid = request.session["userid"]
    qry = User.objects.get(id=request.session["userid"])
    from django.db.models import Q

    res = Chat.objects.filter(Q(FROM_ID_id=fromid, TO_ID_id=toid) | Q(FROM_ID_id=toid, TO_ID_id=fromid)).order_by('id')
    l = []

    for i in res:
        l.append({"id": i.id, "message": i.chat, "to": i.TO_ID_id, "date": i.date, "from": i.FROM_ID_id})

    return JsonResponse({"data": l, 'name': qry.first_name,'photo':"/static/admin.png", 'toid': request.session["userid"]})


@login_required(login_url='/myapp/login_get/')
def chat_send(request, msg):
    lid = request.user.id
    toid = request.session["userid"]
    message = msg

    import datetime
    d = datetime.datetime.now().date()
    chatobt = Chat()
    chatobt.chat = message
    chatobt.TO_ID_id = toid
    chatobt.FROM_ID_id = lid
    chatobt.date = d
    chatobt.save()

    return JsonResponse({"status": "ok"})





@login_required(login_url='/myapp/login_get/')
def admchat1(request,id):
    print(id,"jjjjjjjjjjj")
    # request.session["userid"] = id
    # cid = str(request.session["userid"])
    request.session["userid"] = str(id)
    print(id,"fffffffffffff")
    qry = Student.objects.get(AUTHUSER_id=id)
    print(qry)
    Chat.objects.filter(TO_ID=1, FROM_ID=id).update(read="read")

    return render(request, "Admin/AdmChat.html", {'name': qry.name,'photo':qry.photo, 'toid': id})


@login_required(login_url='/myapp/login_get/')
def admchat_view(request):
    fromid = request.user.id
    toid = request.session["userid"]
    qry = Student.objects.get(AUTHUSER=User.objects.get(id=request.session["userid"]))
    from django.db.models import Q

    res = Chat.objects.filter(Q(FROM_ID_id=fromid, TO_ID_id=toid) | Q(FROM_ID_id=toid, TO_ID_id=fromid)).order_by('id')
    l = []

    for i in res:
        l.append({"id": i.id, "message": i.chat, "to": i.TO_ID_id, "date": i.date, "from": i.FROM_ID_id})

    return JsonResponse({"data": l, 'name': qry.name, 'photo':qry.photo, 'toid': request.session["userid"]})


@login_required(login_url='/myapp/login_get/')
def admchat_send(request, msg):
    lid = request.user.id
    toid = request.session["userid"]
    message = msg

    import datetime
    d = datetime.datetime.now().date()
    chatobt = Chat()
    chatobt.chat = message
    chatobt.TO_ID_id = toid
    chatobt.FROM_ID_id = lid
    chatobt.date = d
    chatobt.save()

    return JsonResponse({"status": "ok"})



def forgot_password(request):
    return render(request,'forgetpass.html')


def forgotpassword_post(request):


    email=request.POST['email']

    if User.objects.filter(username=email).exists():

        import random
        new_pass = random.randint(00000, 99999)
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login("mainprojectedu@gmail.com", " hxnx egbz vlzx mtlw")  # App Password
        to = email
        subject = "Test Email"
        body = "Your new password is " + str(new_pass)
        msg = f"Subject: {subject}\n\n{body}"
        server.sendmail("s@gmail.com", to, msg)  # Disconnect from the server
        server.quit()

        user = User.objects.get(username=email)
        user.set_password(str(new_pass))
        user.save()
        messages.success(request, 'Password sent to your email')
        return redirect('/myapp/login_get/')
    else:
        messages.warning(request, 'email not  exists')
        return redirect('/myapp/forgot_password/')


@login_required(login_url='/myapp/login_get/')
def stuans_get(request,id):
    count=Chat.objects.filter(FROM_ID=1,TO_ID=request.user,read="pending").count()
    data=Question.objects.get(id=id)
    return render(request, 'student/stu_answer.html',{'data':data,'count':count})

@login_required(login_url='/myapp/login_get/')
def stuans_post(request):
    a = request.POST['answer']
    id=request.POST['id']

    if Answer.objects.filter(QUESTION_id=id,STUDENT=Student.objects.get(AUTHUSER=request.user)).exists():
        messages.error(request, 'Already answered')
        return redirect('/myapp/stuviewqn_get/#abc')
    else:
        obj = Answer()
        obj.answer = a
        obj.QUESTION_id=id
        obj.STUDENT=Student.objects.get(AUTHUSER=request.user)
        obj.save()
        messages.success(request, 'Answer saved')
        return redirect('/myapp/stuviewqn_get/#abc')

import random
@login_required(login_url='/myapp/login_get/')
def stuviewqn_get(request,id):
    count=Chat.objects.filter(FROM_ID=1,TO_ID=request.user,read="pending").count()
    if Answer.objects.filter(STUDENT__AUTHUSER_id=request.user.id).exists():
        return HttpResponse('''<script>alert("You have already finished");window.location='/myapp/stuviewqncat_get/#abc'</script>''')
    else:
        data=Question.objects.filter(QUESTIONCAT_id=id)
        return render(request, 'student/stu_viewqn.html', {'data': data,'count':count})


import json
from django.http import JsonResponse

@login_required(login_url='/myapp/login_get/')
def save_answers(request):
    if request.method == "POST":
        data = json.loads(request.body)
        answers = data.get("answers", {})

        for qid, ans in answers.items():
            obj=Answer()
            obj.QUESTION_id=qid
            obj.answer=ans
            obj.STUDENT=Student.objects.get(AUTHUSER=request.user)
            obj.save()

        return JsonResponse({"status": "success"})

    return JsonResponse({"error": "Invalid request"}, status=400)

@login_required(login_url='/myapp/login_get/')
def piechart_get(request, id):
    question = Question.objects.get(id=id)

    option1_count = Answer.objects.filter(
        QUESTION=question,
        answer=question.option1
    ).count()

    option2_count = Answer.objects.filter(
        QUESTION=question,
        answer=question.option2
    ).count()

    option3_count = Answer.objects.filter(
        QUESTION=question,
        answer=question.option3
    ).count()

    option4_count = Answer.objects.filter(
        QUESTION=question,
        answer=question.option4
    ).count()

    print(option1_count,"1")
    print(option2_count,"2")
    print(option3_count,"3")
    print(option4_count,"4")

    return render(request, 'Admin/piechart.html', {
        'question': question,
        'option1': option1_count,
        'option2': option2_count,
        'option3': option3_count,
        'option4': option4_count,
    })

@login_required(login_url='/myapp/login_get/')
def stuviewpiechart_get(request,id):
    count=Chat.objects.filter(FROM_ID=1,TO_ID=request.user,read="pending").count()
    question = Question.objects.get(id=id)

    option1_count = Answer.objects.filter(
        QUESTION=question,
        answer=question.option1
    ).count()

    option2_count = Answer.objects.filter(
        QUESTION=question,
        answer=question.option2
    ).count()

    option3_count = Answer.objects.filter(
        QUESTION=question,
        answer=question.option3
    ).count()

    option4_count = Answer.objects.filter(
        QUESTION=question,
        answer=question.option4
    ).count()

    print(option1_count,"1")
    print(option2_count,"2")
    print(option3_count,"3")
    print(option4_count,"4")

    return render(request, 'student/stdpiechart.html', {
        'question': question,
        'option1': option1_count,
        'option2': option2_count,
        'option3': option3_count,
        'option4': option4_count,
        'count':count
    })

# def stucg_get(request):
#     return render(request,'student/stu_careerguidance.html')

#===================Start==============================================

import json
from django.contrib.auth.decorators import login_required
import google.generativeai as genai

@login_required(login_url='/myapp/login_get/')
def stucg_get(request):

    count = Chat.objects.filter(FROM_ID=1, TO_ID=request.user, read="pending").count()

    student = Student.objects.get(AUTHUSER=request.user)

    # ----------------------------
    # MARK DATA
    # ----------------------------
    marks = Mark.objects.filter(STUDENT=student)
    has_marks = marks.exists()

    programming = []
    core_subject = []
    communication = []
    problem_solving = []

    for m in marks:
        try:
            score = float(m.mark)
        except:
            continue

        subject = m.subjectname.lower()

        if "lab" in subject or "program" in subject:
            programming.append(score)

        elif "math" in subject or "algorithm" in subject:
            problem_solving.append(score)

        elif ("seminar" in subject or
              "communication" in subject or
              "presentation" in subject or
              "soft skill" in subject):
            communication.append(score)

        else:
            core_subject.append(score)

    def avg(lst):
        return round(sum(lst)/len(lst), 2) if lst else 0

    # ----------------------------
    # 🔥 CREATIVITY SCORE
    # ----------------------------
    creativity_answers = CreativityAnswer.objects.filter(STUDENT=student)

    creativity_scores = []

    for ans in creativity_answers:
        text = ans.answer.lower()

        # clean A), B)
        text = text.replace("a)", "").replace("b)", "").strip()

        score = 50  # default

        # High
        if any(word in text for word in [
            "extremely", "very", "leader", "captain",
            "excellent", "competitive", "optimize",
            "track progress", "very strong"
        ]):
            score = 90

        # Good
        elif any(word in text for word in [
            "good", "motivated", "quite",
            "above average", "interested"
        ]):
            score = 75

        # Medium
        elif any(word in text for word in [
            "average", "moderate", "somewhat", "neutral"
        ]):
            score = 50

        # Low
        elif any(word in text for word in [
            "not interested", "rarely", "below average",
            "not motivated", "never"
        ]):
            score = 25

        creativity_scores.append(score)

    creativity_score = avg(creativity_scores)

    # ----------------------------
    # 🎯 FINAL SKILL CALCULATION
    # ----------------------------

    if has_marks:
        programming_score = avg(programming)
        core_score = avg(core_subject)
        communication_score = avg(communication)
        problem_score = avg(problem_solving)
    else:
        # 🔥 Fallback using creativity
        programming_score = round(creativity_score * 0.8, 2)
        core_score = round(creativity_score * 0.7, 2)
        communication_score = round(creativity_score * 0.9, 2)
        problem_score = round(creativity_score * 0.85, 2)

    # ----------------------------
    # 📊 GRAPH DATA
    # ----------------------------

    skill_labels = [
        "Programming",
        "Core Knowledge",
        "Communication",
        "Problem Solving",
        "Creativity"
    ]

    skill_scores = [
        programming_score,
        core_score,
        communication_score,
        problem_score,
        creativity_score
    ]

    overall_score = round(sum(skill_scores)/len(skill_scores)) if skill_scores else 0

    # ----------------------------
    # 🤖 AI GUIDANCE
    # ----------------------------

    performance_data = {
        "Programming": programming_score,
        "Core Knowledge": core_score,
        "Communication": communication_score,
        "Problem Solving": problem_score,
        "Creativity": creativity_score
    }
#==============================Careerr insights=======================================
    #genai.configure(api_key="AIzaSyBiogZgL_4A9kC7PKtWVs4Rx6nuONKZmAY")
    # genai.configure(api_key="AIzaSyDXnZyE9e4lvQa9-J-AOgPhsCSK4eEEWx0")
    genai.configure(api_key="AIzaSyBYmooKpHKeESxHokMjauL6l0aiGkgp2nE")
    model = genai.GenerativeModel("gemini-flash-latest")

    prompt = f"""
    A student has the following skill scores out of 100:

    {performance_data}

    Tasks:
    1. Suggest career paths
    2. Give improvement tips in points

    Do NOT use bold.
    Do NOT use asterisks.
    Return plain text only.
    """

    try:
        response = model.generate_content(prompt)
        ai_guidance = response.text
    except:
        ai_guidance = "AI guidance temporarily unavailable."

    # ----------------------------
    # CONTEXT
    # ----------------------------

    context = {
        "skill_labels": json.dumps(skill_labels),
        "skill_scores": json.dumps(skill_scores),
        "overall_score": overall_score,
        "ai_guidance": ai_guidance,
        "creativity_score": creativity_score,
        "used_creativity_fallback": not has_marks,
        'count': count
    }

    return render(request, "student/stu_careerguidance.html", context)


#=====================================end======================================================
@login_required(login_url='/myapp/login_get/')
def stumarks_get(request):
    count=Chat.objects.filter(FROM_ID=1,TO_ID=request.user,read="pending").count()

    data=Mark.objects.filter(STUDENT__AUTHUSER_id=request.user.id)
    return render(request,'student/stumarks.html',{'data':data,'count':count})

@login_required(login_url='/myapp/login_get/')
def stumarks_post(request):
    subjectname=request.POST['subjectname']
    type=request.POST['type']
    mark=request.POST['mark']
    sem=request.POST['Semester']

    print(request.user.id,"uuuuuuuuuuuuuuuuuuuu")

    m=Mark()
    m.subjectname=subjectname
    m.type=type
    m.mark=mark
    m.semester=sem
    m.STUDENT=Student.objects.get(AUTHUSER=request.user.id)
    m.save()
    return redirect('/myapp/stumarks_get/#abc')

@login_required(login_url='/myapp/login_get/')
def stuviewmarks_get(request):
    count=Chat.objects.filter(FROM_ID=1,TO_ID=request.user,read="pending").count()
    data=Mark.objects.filter(STUDENT__AUTHUSER_id=request.user.id)
    return render(request,'student/stuviewmarks.html',{'data':data,'count':count})


@login_required(login_url='/myapp/login_get/')
def stueditmarks_get(request,id):
    count=Chat.objects.filter(FROM_ID=1,TO_ID=request.user,read="pending").count()
    data=Mark.objects.get(id=id)
    return render(request,'student/stueditmarks.html',{'data':data,'count':count})


@login_required(login_url='/myapp/login_get/')
def stueditmarks_post(request):
    subjectname = request.POST['subjectname']
    type = request.POST['type']
    mark = request.POST['mark']
    id=request.POST['id']
    sem=request.POST['Semester']

    m =Mark.objects.get(id=id)
    m.subjectname = subjectname
    m.type = type
    m.mark = mark
    m.Semester = sem
    m.save()
    return redirect('/myapp/stumarks_get/#abc')

@login_required(login_url='/myapp/login_get/')
def dltmarks_get(request,id):
    count=Chat.objects.filter(FROM_ID=1,TO_ID=request.user,read="pending").count()
    Mark.objects.filter(id=id).delete()
    return redirect('/myapp/stumarks_get/#abc',{'count':count})


# def viewstuperformance_get(request,id):
#     m=Mark.objects.get(id=id)
#     return render(request,'student/ownmark.html',{'data':m})
#
@login_required(login_url='/myapp/login_get/')
def map_level(value):
    value = value.lower()
    if value == "high":
        return 2
    elif value == "medium":
        return 1
    else:
        return 0


import numpy as np
import joblib
from tensorflow.keras.models import load_model
from django.shortcuts import render, get_object_or_404

from .models import Mark

# LOAD MODEL & SCALER (once)
model = load_model(r"C:\Users\LENOVO\PycharmProjects\Edulynk\myapp\student_performance_model.h5")
# model = load_model("student_performance_model.h5")
scaler = joblib.load(r"C:\Users\LENOVO\PycharmProjects\Edulynk\myapp\scaler.pkl")
# scaler = joblib.load("scaler.pkl")
@login_required(login_url='/myapp/login_get/')
def viewstuperformance_get(request, id):
    m = get_object_or_404(Mark, id=id)

    # =========================
    # PREPARE INPUT DATA
    # =========================
    input_data = [[
        float(m.python),
        float(m.ai),
        float(m.dbms),
        float(m.java),
        float(m.ds),
        float(m.cn),
        map_level(m.logicalreasoning),
        map_level(m.problemsolving),
        map_level(m.creativity),
        map_level(m.communicationskills),
        map_level(m.technicalinterest),
        map_level(m.managementinterest),
        map_level(m.researchinterest)
    ]]

    # SCALE DATA
    input_scaled = scaler.transform(input_data)

    # PREDICT
    prediction = model.predict(input_scaled)
    pred_class = np.argmax(prediction)

    # MAP OUTPUT
    if pred_class == 2:
        performance = "Excellent"
    elif pred_class == 1:
        performance = "Average"
    else:
        performance = "Weak"

    return render(
        request,
        "student/ownmark.html",
        {
            "data": m,
            "performance": performance
        }
    )


# art category
@login_required(login_url='/myapp/login_get/')
def addartcategory_get(request):
    return render(request,'Admin/adm_addartcat.html')

@login_required(login_url='/myapp/login_get/')
def addartcategory_post(request):
    category=request.POST['category']

    obj=Artcategory()
    obj.categoryname=category
    obj.save()
    return redirect('/myapp/viewartcat_get/#a')

@login_required(login_url='/myapp/login_get/')
def viewartcat_get(request):
    data=Artcategory.objects.all()
    return render(request, 'Admin/adm_viewartcat.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def editartcat_get(request,id):
    data=Artcategory.objects.get(id=id)
    return render(request,'Admin/adm_editartcat.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def editartcat_post(request):
    category=request.POST['category']
    id=request.POST['id']
    data=Artcategory.objects.get(id=id)
    data.categoryname=category
    data.save()
    return redirect('/myapp/viewartcat_get/#a')

@login_required(login_url='/myapp/login_get/')
def dltartcat_get(request,id):
    Artcategory.objects.get(id=id).delete()
    return redirect('/myapp/viewartcat_get/#a')

@login_required(login_url='/myapp/login_get/')
def addcreativityqns_get(request,id):
    data=Artcategory.objects.get(id=id)
    return render(request,'Admin/adm_addcreativityqn.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def viewcreativityqns(request,id):
    data=Creativityqn.objects.filter(ARTCATEGORY_id=id)
    request.session['artcat_id'] = id
    return render(request,'Admin/adm_viewcreativityqn.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def addcreativityqns_post(request):
    qn=request.POST['question']
    op1=request.POST['option1']
    op2=request.POST['option2']
    op3=request.POST['option3']
    op4=request.POST['option4']
    id=request.POST['id']

    obj=Creativityqn()
    obj.artcatqn=qn
    obj.option1=op1
    obj.option2=op2
    obj.option3=op3
    obj.option4=op4
    obj.ARTCATEGORY=Artcategory.objects.get(id=id)
    obj.save()
    return redirect('/myapp/viewartcat_get/#a')


@login_required(login_url='/myapp/login_get/')
def editcreativityqns_get(request,id):
    data=Creativityqn.objects.get(id=id)
    return render(request,'Admin/adm_editcreativityqn.html',{'data':data})


@login_required(login_url='/myapp/login_get/')
def editcreativityqns_post(request):
    qn=request.POST['question']
    op1=request.POST['option1']
    op2=request.POST['option2']
    op3=request.POST['option3']
    op4=request.POST['option4']
    id=request.POST['id']

    obj=Creativityqn.objects.get(id=id)
    obj.artcatqn=qn
    obj.option1=op1
    obj.option2=op2
    obj.option3=op3
    obj.option4=op4
    obj.save()
    return redirect(f'''/myapp/viewcreativityqns/{request.session['artcat_id']}#a''')

@login_required(login_url='/myapp/login_get/')
def dltcreativityqns_get(request,id):
    Creativityqn.objects.get(id=id).delete()
    return redirect(f'''/myapp/viewcreativityqns/{request.session['artcat_id']}#a''')


@login_required(login_url='/myapp/login_get/')
def addqncat_get(request):
    return render(request,'Admin/adm_addqncat.html')
@login_required(login_url='/myapp/login_get/')
def addqncat_post(request):
    category=request.POST['category']
    obj=QnCategory()
    obj.categoryname=category
    obj.save()
    return redirect('/myapp/viewqncat_get/#a')
@login_required(login_url='/myapp/login_get/')
def viewqncat_get(request):
    data=QnCategory.objects.all()
    return  render(request,"Admin/adm_viewqncat.html",{'data':data})

@login_required(login_url='/myapp/login_get/')
def editqncat_get(request,id):
    data=QnCategory.objects.get(id=id)
    return render(request,'Admin/adm_editqncat.html',{'data':data})

@login_required(login_url='/myapp/login_get/')
def editqncat_post(request):
    category=request.POST['category']
    id=request.POST['id']
    obj=QnCategory.objects.get(id=id)
    obj.categoryname=category
    obj.save()
    return redirect('/myapp/viewqncat_get/#a')

@login_required(login_url='/myapp/login_get/')
def dltqncat_get(request,id):
    QnCategory.objects.get(id=id).delete()
    return redirect('/myapp/viewqncat_get/#a')

@login_required(login_url='/myapp/login_get/')
def stuviewqncat_get(request):
    count=Chat.objects.filter(FROM_ID=1,TO_ID=request.user,read="pending").count()
    data=QnCategory.objects.all()
    return render(request,'student/stu_viewqncat.html',{'data':data,'count':count})

@login_required(login_url='/myapp/login_get/')
def stuviewartcat_get(request):
    count=Chat.objects.filter(FROM_ID=1,TO_ID=request.user,read="pending").count()
    data=Artcategory.objects.all()
    return render(request,'student/stu_viewartcat.html',{'data':data,'count':count})

@login_required(login_url='/myapp/login_get/')
def stuviewcreativityqn_get(request,id):
    count=Chat.objects.filter(FROM_ID=1,TO_ID=request.user,read="pending").count()
    if CreativityAnswer.objects.filter(STUDENT__AUTHUSER_id=request.user.id,CREATIVITYQN__ARTCATEGORY_id=id).exists():
        return HttpResponse('''<script>alert("You have already finished");window.location='/myapp/stuviewartcat_get/#a'</script>''')
    else:
        data=Creativityqn.objects.filter(ARTCATEGORY_id=id)
        return render(request,'student/stu_viewartqn.html',{'data':data,'count':count})

@login_required(login_url='/myapp/login_get/')
def save_answersart(request):
    if request.method == "POST":
        data = json.loads(request.body)
        answers = data.get("answers", {})

        for qid, ans in answers.items():
            obj=CreativityAnswer()
            obj.CREATIVITYQN_id=qid
            obj.answer=ans
            obj.STUDENT=Student.objects.get(AUTHUSER=request.user)
            obj.save()

        return JsonResponse({"status": "success"})

    return JsonResponse({"error": "Invalid request"}, status=400)




#============================final===================

from collections import defaultdict

def evaluate_creativity(student_id):
    answers = CreativityAnswer.objects.filter(STUDENT_id=student_id)

    category_data = defaultdict(lambda: {"total": 0, "count": 0})

    for ans in answers:
        question = ans.CREATIVITYQN
        category = question.ARTCATEGORY.categoryname

        # scoring based on option position
        if ans.answer == question.option1:
            score = 4
        elif ans.answer == question.option2:
            score = 3
        elif ans.answer == question.option3:
            score = 2
        elif ans.answer == question.option4:
            score = 1
        else:
            score = 0

        category_data[category]["total"] += score
        category_data[category]["count"] += 1

    results = []

    for category, values in category_data.items():
        avg = values["total"] / values["count"]
        percentage = (avg / 4) * 100

        if percentage >= 75:
            level = "High"
        elif percentage >= 50:
            level = "Moderate"
        else:
            level = "Low"

        results.append({
            "category": category,
            "percentage": round(percentage, 2),
            "level": level
        })

    return results

def generate_ai_tips(performance_data):
    import google.generativeai as genai
    #============================Smartt summary tips====================
    genai.configure(api_key="AIzaSyBYmooKpHKeESxHokMjauL6l0aiGkgp2nE")
    # genai.configure(api_key="AIzaSyDmHFqdz0ezPQAxsg73RF3Mg1QjPLk4xhU")
    #genai.configure(api_key="AIzaSyAzDGtSnvPjjt5lpX4-ElL-uO0i0EzGOw0")
    #genai.configure(api_key="AIzaSyBnszoCMe56aOz0jyfXnqwe11jrIfj5Fv8")

    model = genai.GenerativeModel("gemini-flash-latest")

    prompt = f"""
    A student has the following creativity performance:

    {performance_data}

    Give personalized improvement tips for each category.make the tips in point wise,not description

    Rules:
    - Do NOT use bold text.
    - Do NOT use asterisks (*).
    - Return plain text only.
    """

    response = model.generate_content(prompt)

    return response.text.strip()







import json
import google.generativeai as genai
def generate_summary(student_id):

    answers_queryset = Answer.objects.filter(STUDENT_id=student_id)

    if not answers_queryset.exists():
        return {
            "summary": "No responses available for this student.",
            "resources": []
        }

    student_answers = []

    for ans in answers_queryset:

        question = "Unknown Question"
        category = "Unknown Category"
        answer_text = ans.answer

        try:
            if ans.QUESTION:
                question = ans.QUESTION.question

                if ans.QUESTION.QUESTIONCAT:
                    category = ans.QUESTION.QUESTIONCAT.categoryname
        except:
            pass

        student_answers.append({
            "category": category,
            "question": question,
            "answer": answer_text
        })

    prompt = f"""
    A student answered the following creativity assessment questions.

    Student responses:
    {student_answers}

    Tasks:
    1. Generate a short summary about the student's creativity and thinking style (4-5 lines)
    2. Assign a creativity score out of 10
    3. Identify 3 strengths
    4. Identify 2 areas of improvement
    5. Suggest a suitable career domain (e.g., AI, Design, Business, etc.)
    6. Suggest 3 study materials or learning resources with title and link

    Return JSON format:

    {{
    "summary": "...",
    "creativity_score": "...",
    "thinking_style": "...",
    "strengths": ["...", "...", "..."],
    "improvements": ["...", "..."],
    "career_suggestion": "...",
    "resources":[
    {{"title":"...", "link":"..."}} ,
    {{"title":"...", "link":"..."}} ,
    {{"title":"...", "link":"..."}}
    ]
    }}

    Return valid JSON only.
    """


#==========Smart Summary==============================
    genai.configure(api_key="AIzaSyBYmooKpHKeESxHokMjauL6l0aiGkgp2nE")
    # genai.configure(api_key="AIzaSyBxdxAwjqW-ud4lCJ9La2RU2uDEz-zKe7Y")
    #genai.configure(api_key="AIzaSyBa-Q1MSIFCebdI5N6My_ZHNXVfojAWtvM")
    #genai.configure(api_key="AIzaSyC5VpM39n-0c_vn7-tdjYtKrjUshx6Gvsk")

    model = genai.GenerativeModel("gemini-flash-latest")

    response = model.generate_content(prompt)

    data = json.loads(response.text)

    return data
import json
@login_required(login_url='/myapp/login_get/')
def stuviewcreativitycon_get(request):
    count=Chat.objects.filter(FROM_ID=1,TO_ID=request.user,read="pending").count()

    # Get logged-in student object
    student = Student.objects.get(AUTHUSER=request.user)

    # =========================
    # Creativity Performance
    # =========================
    performance = evaluate_creativity(student.id)
    ai_tips = generate_ai_tips(performance)

    # =========================
    # Department-Based Quiz Graph
    # =========================

    department_name = student.department

    categories = QnCategory.objects.all()

    quiz_performance = []

    for category in categories:
        count = Answer.objects.filter(
            QUESTION__QUESTIONCAT=category,
            STUDENT__department=department_name
        ).count()

        quiz_performance.append({
            "category": category.categoryname,
            "count": count
        })

    summary_data = generate_summary(student.id)

    context = {
        "performance": performance,
        "performance_json": json.dumps(performance),
        "ai_tips": ai_tips,
        # "quiz_json": json.dumps(quiz_performance),
        # "summary": summary_data["summary"],
        "data": summary_data,
        "resources": summary_data["resources"],
        # "summary" : generate_summary(student.id)
        'count':count
    }

    return render(request, "student/creativitycharts.html", context)







#=========================
from django.shortcuts import render
from .models import Mark, Student
import json
import numpy as np
import re
import google.generativeai as genai

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
from sklearn.preprocessing import MinMaxScaler
from django.contrib.auth.decorators import login_required

@login_required(login_url='/myapp/login_get/')
def viewmarks_get(request):
    count = Chat.objects.filter(FROM_ID=1, TO_ID=request.user, read="pending").count()

    try:
        student = Student.objects.get(AUTHUSER_id=request.user.id)
    except Student.DoesNotExist:
        return render(request, "student/stu_markcharts.html", {'count': count})

    marks = Mark.objects.filter(STUDENT=student)

    semester_data = {}
    total_marks = 0
    total_subjects = 0

    skill_data = {"Core": 0, "Elective": 0, "Non-core": 0}
    skill_count = {"Core": 0, "Elective": 0, "Non-core": 0}

    # =============================
    # HELPER FUNCTION (NEW)
    # =============================
    def marks_to_gpa(mark):
        if mark >= 90:
            return 10
        elif mark >= 80:
            return 9
        elif mark >= 70:
            return 8
        elif mark >= 60:
            return 7
        elif mark >= 50:
            return 6
        else:
            return 0

    # =============================
    # DATA PROCESSING
    # =============================

    for mark in marks:

        sem_match = re.search(r'\d+', mark.semester)
        if not sem_match:
            continue

        sem_number = int(sem_match.group())
        mark_value = int(mark.mark)

        total_marks += mark_value
        total_subjects += 1

        if sem_number not in semester_data:
            semester_data[sem_number] = {
                "core_total": 0,
                "core_count": 0,
                "noncore_total": 0,
                "noncore_count": 0
            }

        if mark.type in ["Core", "Elective"]:
            semester_data[sem_number]["core_total"] += mark_value
            semester_data[sem_number]["core_count"] += 1

        elif mark.type == "Non-core":
            semester_data[sem_number]["noncore_total"] += mark_value
            semester_data[sem_number]["noncore_count"] += 1

        if mark.type in skill_data:
            skill_data[mark.type] += mark_value
            skill_count[mark.type] += 1

    sorted_semesters = sorted(semester_data.keys())

    sem_labels = []
    core_avgs = []
    noncore_avgs = []

    for sem in sorted_semesters:
        data = semester_data[sem]

        core_avg = round(data["core_total"] / data["core_count"], 2) if data["core_count"] > 0 else 0
        noncore_avg = round(data["noncore_total"] / data["noncore_count"], 2) if data["noncore_count"] > 0 else 0

        sem_labels.append(f"S{sem}")
        core_avgs.append(core_avg)
        noncore_avgs.append(noncore_avg)

    # =============================
    # LSTM Prediction
    # =============================

    pred_core = 0
    pred_noncore = 0

    if len(sorted_semesters) >= 2:

        def train_lstm(series):
            series = np.array(series).reshape(-1, 1)
            scaler = MinMaxScaler()
            scaled = scaler.fit_transform(series)

            X, y = [], []

            for i in range(1, len(scaled)):
                X.append(scaled[i-1:i])
                y.append(scaled[i])

            X = np.array(X).reshape(-1, 1, 1)
            y = np.array(y)

            model = Sequential()
            model.add(LSTM(32, activation='relu', input_shape=(1, 1)))
            model.add(Dense(1))
            model.compile(optimizer='adam', loss='mse')
            model.fit(X, y, epochs=100, verbose=0)

            last_value = scaled[-1].reshape((1, 1, 1))
            prediction = model.predict(last_value, verbose=0)
            prediction = scaler.inverse_transform(prediction)

            return round(float(prediction[0][0]), 2)

        pred_core = train_lstm(core_avgs)
        pred_noncore = train_lstm(noncore_avgs)

        next_sem = max(sorted_semesters) + 1
        sem_labels.append(f"S{next_sem} (Predicted)")
        core_avgs.append(pred_core)
        noncore_avgs.append(pred_noncore)

    # =============================
    # CORRECT CGPA CALCULATION (OUT OF 10)
    # =============================

    total_credit_points = 0
    total_credits = 0

    semester_gpas = []

    # --- Actual semesters ---
    for mark in marks:
        sem_match = re.search(r'\d+', mark.semester)
        if not sem_match:
            continue

        mark_value = int(mark.mark)
        credit = getattr(mark, "credit", 3)

        gpa = marks_to_gpa(mark_value)

        total_credit_points += gpa * credit
        total_credits += credit

    # --- Semester-wise SGPA ---
    for i in range(len(core_avgs)):
        avg_mark = (core_avgs[i] + noncore_avgs[i]) / 2 if (core_avgs[i] and noncore_avgs[i]) else max(core_avgs[i], noncore_avgs[i])
        semester_gpas.append(marks_to_gpa(avg_mark))

    # --- Predicted semester contribution ---
    if pred_core > 0:
        predicted_mark = (pred_core + pred_noncore) / 2
        predicted_gpa = marks_to_gpa(predicted_mark)

        semester_gpas[-1] = predicted_gpa  # replace last predicted

        assumed_credit = 20  # average semester credits
        total_credit_points += predicted_gpa * assumed_credit
        total_credits += assumed_credit

    # --- Final CGPA ---
    cgpa = round(total_credit_points / total_credits, 2) if total_credits > 0 else 0

    # =============================
    # Overall & Skill Analysis
    # =============================

    overall_score = round(total_marks / total_subjects, 2) if total_subjects > 0 else 0

    skill_labels = []
    skill_scores = []

    for key in skill_data:
        avg = round(skill_data[key] / skill_count[key], 2) if skill_count[key] > 0 else 0
        skill_labels.append(key)
        skill_scores.append(avg)

    # =============================
    # GENERATIVE AI ANALYSIS
    # =============================
#======================================Semesterr outlook==============
    #genai.configure(api_key="AIzaSyDT0KXd9kPiFI7EmxGz8T9tScvoOUwNHIA")
   # genai.configure(api_key="AIzaSyAZxM0zMWiQ6NSUBqlgbjsd5GWaYgHy2Z4")
    genai.configure(api_key="AIzaSyBYmooKpHKeESxHokMjauL6l0aiGkgp2nE")
    # genai.configure(api_key="AIzaSyCOCwTsPJTaWFedHyMygqBr9twV-ykz1zA")
    model = genai.GenerativeModel("gemini-flash-latest")

    performance_summary = f"""
    Overall Score: {overall_score} out of 100
    Core Average: {skill_scores[0]}
    Elective Average: {skill_scores[1]}
    Non-Core Average: {skill_scores[2]}
    CGPA: {cgpa} / 10
    """

    prompt = f"""
    A student has the following academic performance:

    {performance_summary}

    Give:
    1. Skill-based analysis
    2. Department level performance insight
    3. Mention strengths and weaknesses
    4. Provide improvement tips in point-wise format
    5. Mention score clearly as out of 100
    6. Comment on CGPA trend

    Rules:
    - No bold
    - No *
    - Plain text only
    """

    response = model.generate_content(prompt)
    ai_analysis = response.text

    context = {
        "sem_labels": json.dumps(sem_labels),
        "core_avgs": json.dumps(core_avgs),
        "noncore_avgs": json.dumps(noncore_avgs),
        "overall_score": overall_score,
        "skill_labels": json.dumps(skill_labels),
        "skill_scores": json.dumps(skill_scores),
        "ai_analysis": ai_analysis,
        "cgpa": cgpa,
        "semester_gpas": json.dumps(semester_gpas),
        'count': count
    }

    return render(request, "student/stu_markcharts.html", context)

@login_required(login_url='/myapp/login_get/')
def s_changepass_get(request):
    count=Chat.objects.filter(FROM_ID=1,TO_ID=request.user,read="pending").count()

    return render(request,'student/changepassword.html',{'count':count})

@login_required(login_url='/myapp/login_get/')
def s_changepass_post(request):
    name=request.POST['username']
    p = request.POST['password']
    ps = request.POST['Confirm_password']
    user=request.user
    if user.check_password(name):
        if p==ps:
            user.set_password(p)
            user.save()
            logout(request)
            messages.success(request, 'Password Updated Successfully')
            return redirect('/myapp/login_get/')
        else:
            messages.error(request, 'Password does not match')
            return redirect('/myapp/changepass_get/')
    else:
        messages.error(request, 'Incorrect current password')
        return redirect('/myapp/changepass_get/')



def stuviewfeedback_get(request):
    obj = Feedback.objects.all()
    return render(request, 'student/stu_viewfeedback.html', {'data': obj})