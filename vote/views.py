from itertools import count

from django.db.models import Count

from student.models import Student
from django.http import HttpResponseRedirect, HttpResponse
from django.shortcuts import render
from vote.models import Vote
from request_voting.models import Request
from result.models import Result
from voting_percentage.models import Percentage
# Create your views here.
def post_vote(request,idd):
    kk=request.session["post"]
    ss=request.session["u_id"]
    obb=Request.objects.get(request_id=idd)
    context={
        'b':obb
    }
    if request.method == 'POST':
        obj=Vote.objects.filter(request_id=idd,student_id=ss)
        if len(obj)>0:
            return HttpResponse("Already votted this position")
        else:
            obj=Vote()
            obj.vote="voted"
            obj.student_id=ss
            obj.request_id=idd
            obj.vpost=obb.position
            obj.save()

            obk=Result.objects.get(request_id=idd)
            obk.result=int(obk.result)+1
            obk.save()

            return HttpResponseRedirect('/request_voting/position/')
    return render(request,'vote/vote.html',context)

#
import matplotlib.pyplot as plt
from io import BytesIO
import base64
from django.db.models import Count
from django.shortcuts import render
from voting_percentage.models import Percentage

def view_category_percentage(request):
    # # Retrieve data from the database
    # position_results = Vote.objects.values('vpost').annotate(total_votes=Count('vote'))
    # print(position_results)
    # # Calculate the total number of votes cast
    # total_votes_cast=0
    # stobj=Student.objects.all()
    # tot=len(stobj)
    #
    # # Calculate the percentage of votes for each position and save to Percentage model
    # labels=[]
    # data=[]
    # grp=[]
    # for position in position_results:
    #     labels = []
    #     data = []
    #     print('hello',position)
    #     obvots = Vote.objects.filter(vpost=position['vpost'])
    #     total_votes_cast=len(obvots)
    #     try:
    #         # percentage_value = (position['total_votes'] / total_votes_cast) * 100
    #         percentage_value = (total_votes_cast/tot) * 100
    #     except:
    #         percentage_value=0
    #     obk = Percentage(position=position['vpost'], percentage=percentage_value, total_votes=position['total_votes'])
    #     obk.save()
    #     labels.append('Votted')
    #     data.append(percentage_value)
    #     labels.append('Pending')
    #     data.append(100-percentage_value)
    #     print(labels)
    #     print(data)
    #
    #     plt.pie(data, labels=labels, autopct='%1.1f%%', startangle=90)
    #     plt.title(position['vpost'])
    #
    #
    #     # fig, ax = plt.subplots()
    #     # ax.pie(data, labels=labels, autopct='%1.1f%%', startangle=90)
    #     # ax.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle
    #
    #     # Convert the plot to a PNG image
    #     buffer = BytesIO()
    #     # plt.title = 'aaaaaaaa'
    #
    #
    #
    #     plt.savefig(buffer, format='png')
    #     buffer.seek(0)
    #     image_png = buffer.getvalue()
    #     buffer.close()
    #
    #     # Embed the PNG image in the HTML response
    #     graphic = base64.b64encode(image_png).decode('utf-8')
    #     grp.append(graphic)
    #     plt.close()
    #
    # # Pass the graphic and other context variables to the template
    # context = {
    #     'position_results': position_results,
    #     'total_votes_cast': total_votes_cast,
    #     'graphic': grp
    # }
    # Retrieve data from the database
    position_results = Vote.objects.values('vpost').annotate(total_votes=Count('vote'))
    print(position_results)
    # Calculate the total number of votes cast
    total_votes_cast = 0
    stobj = Student.objects.all()
    tot = len(stobj)

    # Calculate the percentage of votes for each position and save to Percentage model
    labels = []
    data = []
    grp = []
    for position in position_results:
        labels = []
        data = []
        print('hello', position)
        obvots = Vote.objects.filter(vpost=position['vpost'])
        total_votes_cast = len(obvots)

        # result = Vote.objects.filter(vpost=position['vpost']).values('request__student__name').annotate(total)

        result = Result.objects.filter(request__position=position['vpost'])
        obbb = Result()
        total = 0
        for it in result:
            # obbb.request.student.name
            print(it.request.student.name, it.result)
            labels.append(it.request.student.name)
            data.append(it.result)
            total += int(it.result)

        # try:
        #     # percentage_value = (position['total_votes'] / total_votes_cast) * 100
        #     percentage_value = (total_votes_cast/tot) * 100
        # except:
        #     percentage_value=0
        # obk = Percentage(position=position['vpost'], percentage=percentage_value, total_votes=position['total_votes'])
        # obk.save()
        # labels.append('Votted')
        # data.append(percentage_value)
        # labels.append('Pending')
        # data.append(100-percentage_value)
        # print(labels)
        # print(data)

        plt.pie(data, labels=labels, autopct=lambda p: '{:.0f}'.format(p * total / 100), startangle=90)
        plt.title(position['vpost'] + " Total votes:" + str(total))
        plt.legend(labels, loc='lower left')

        # fig, ax = plt.subplots()
        # ax.pie(data, labels=labels, autopct='%1.1f%%', startangle=90)
        # ax.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle

        # Convert the plot to a PNG image
        buffer = BytesIO()
        # plt.title = 'aaaaaaaa'

        plt.savefig(buffer, format='png')
        buffer.seek(0)
        image_png = buffer.getvalue()
        buffer.close()

        # Embed the PNG image in the HTML response
        graphic = base64.b64encode(image_png).decode('utf-8')
        grp.append(graphic)
        plt.close()

    # Pass the graphic and other context variables to the template
    context = {
        'position_results': position_results,
        'total_votes_cast': total_votes_cast,
        'graphic': grp
    }

    # return render(request, 'vote/view_student.html', context)

    return render(request, 'vote/category_percentage.html', context)


#
# def view_category_percentage(request):
#     # Aggregate the total number of votes for each position
#     position_results = Vote.objects.values('vpost').annotate(total_votes=Count('vote'))
#
#     # Calculate the total number of votes cast
#     total_votes_cast = Vote.objects.count()
#
#     # Calculate the percentage of votes for each position
#     for position in position_results:
#         position['percentage'] = (position['total_votes'] / total_votes_cast) * 100
#         obk = Percentage(position=position['vpost'], percentage=position['percentage'],total_votes=position['total_votes'])
#         obk.save()
#
#     context = {
#         'position_results': position_results,
#         'total_votes_cast': total_votes_cast,
#     }
#     return render(request, 'vote/category_percentage.html', context)
#
#
# import matplotlib.pyplot as plt
# from io import BytesIO
# import base64
# from django.http import HttpResponse
# from django.shortcuts import render
# from .models import Vote
#
# def pie_chart(request):
#     # Retrieve data from the database
#     position_results = Vote.objects.values('vpost').annotate(total_votes=Count('vote'))
#
#     # Extract labels and data for the chart
#     labels = [result['vpost'] for result in position_results]
#     data = [result['total_votes'] for result in position_results]
#
#     # Create a pie chart using Matplotlib
#     fig, ax = plt.subplots()
#     ax.pie(data, labels=labels, autopct='%1.1f%%', startangle=90)
#     ax.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle
#
#     # Convert the plot to a PNG image
#     buffer = BytesIO()
#     plt.savefig(buffer, format='png')
#     buffer.seek(0)
#     image_png = buffer.getvalue()
#     buffer.close()
#
#     # Embed the PNG image in the HTML response
#     graphic = base64.b64encode(image_png).decode('utf-8')
#
#     return render(request,'vote/your_template.html', {'graphic': graphic})



# def view_vote(request):
#     obb = Vote.objects.all()
#     context = {
#         's': obb
#     }
#     return render(request,'vote/view voting result.html',context)
#
# def view_vote(request):
#     # kk=Vote.objects.get(request)
#     # Retrieve the total number of votes cast for a particular position
#     total_votes = Vote.objects.count()
#     # vv=Vote.student.student_id
#     # Retrieve the individual vote count for each candidate
#     candidates_votes = Result.objects.values('result').annotate(vote_count=Count('request_id'))
#
#     # Calculate the percentage of votes for each candidate
#     for candidate in candidates_votes:
#         candidate['percentage'] = (candidate['vote_count'] / total_votes) * 100
#
#     context = {
#         's': candidates_votes,
#         'total_votes': total_votes,
#         # 'mm':kk
#
#     }
#     return render(request, 'vote/view voting result.html', context)

#

def vote_result(request):
    return render(request, 'vote/voting_result.html')



def stud_view(request):
    # Retrieve data from the database
    position_results = Vote.objects.values('vpost').annotate(total_votes=Count('vote'))
    print(position_results)
    # Calculate the total number of votes cast
    total_votes_cast=0
    stobj=Student.objects.all()
    tot=len(stobj)

    # Calculate the percentage of votes for each position and save to Percentage model
    labels=[]
    data=[]
    grp=[]
    for position in position_results:
        labels = []
        data = []
        print('hello',position)
        obvots = Vote.objects.filter(vpost=position['vpost'])
        total_votes_cast=len(obvots)

        # result = Vote.objects.filter(vpost=position['vpost']).values('request__student__name').annotate(total)

        result=Result.objects.filter(request__position=position['vpost'])
        obbb=Result()
        total=0
        for it in result:
            # obbb.request.student.name
            print(it.request.student.name,it.result)
            labels.append(it.request.student.name)
            data.append(it.result)
            total+=int(it.result)

        # try:
        #     # percentage_value = (position['total_votes'] / total_votes_cast) * 100
        #     percentage_value = (total_votes_cast/tot) * 100
        # except:
        #     percentage_value=0
        # obk = Percentage(position=position['vpost'], percentage=percentage_value, total_votes=position['total_votes'])
        # obk.save()
        # labels.append('Votted')
        # data.append(percentage_value)
        # labels.append('Pending')
        # data.append(100-percentage_value)
        # print(labels)
        # print(data)

        plt.pie(data, labels=labels, autopct=lambda p: '{:.0f}'.format(p * total / 100), startangle=90)
        plt.title(position['vpost']+ " Total votes:"+str(total))
        plt.legend(labels, loc='lower left')


        # fig, ax = plt.subplots()
        # ax.pie(data, labels=labels, autopct='%1.1f%%', startangle=90)
        # ax.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle

        # Convert the plot to a PNG image
        buffer = BytesIO()
        # plt.title = 'aaaaaaaa'



        plt.savefig(buffer, format='png')
        buffer.seek(0)
        image_png = buffer.getvalue()
        buffer.close()

        # Embed the PNG image in the HTML response
        graphic = base64.b64encode(image_png).decode('utf-8')
        grp.append(graphic)
        plt.close()

    # Pass the graphic and other context variables to the template
    context = {
        'position_results': position_results,
        'total_votes_cast': total_votes_cast,
        'graphic': grp
    }

    return render(request, 'vote/view_student.html', context)