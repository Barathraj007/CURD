from django.shortcuts import render

def churnrate(request):

    if request.method == "POST":

        cstart = int(request.POST.get("cstart"))
        clost = int(request.POST.get("clost"))

        if cstart != 0:
            churn = (clost / cstart) * 100

            print("Customers at Start =", cstart)
            print("Customers Lost =", clost)
            print("Customer Churn Rate =", churn)

            return render(request, "new.html", {
                "cstart": cstart,
                "clost": clost,
                "churn": churn
            })

    return render(request, "new.html")