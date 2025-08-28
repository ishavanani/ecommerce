from django.shortcuts import render, redirect
from adminapp.models import register, addcategoryM, SubCategoryM, addplantM
import os
from django.conf import settings

# Create your views here.
def registerF(req):
    if 'submit' in req.POST:
        name = req.POST['name']
        email = req.POST['email']
        password = req.POST['password']
        print(name, email, password)

        data = register(
            name = name,
            email = email,
            password = password,
        )
        data.save()
        print("Data Inserted Successfully...")

    return render(req, "register.html")

def loginF(req):
    error_message = None
    if 'submit' in req.POST:
        email = req.POST['email']
        password = req.POST['password']
        print(email, password)

        if register.objects.filter(email=email, password=password).exists():
            data = register.objects.get(email=email, password=password)

            req.session['user_id'] = data.id
            req.session['user_email'] = data.email
            req.session['user_name'] = data.name

            print('Login successful')
            return redirect('/dashboard')
        else:
            error_message = "Invalid email or password..."
            print("Invalid data")
    return render(req, "login.html", {'error_message': error_message})

def dashboard(req):
    user_name = req.session.get('user_name')
    if 'user_id' not in req.session:
        return redirect('/login')
    
    return render(req, "dashboard.html", {'user_name': user_name})

def logoutF(req):
    req.session.flush()
    return redirect('/login')

def addcategoryF(req):
    user_name = req.session.get('user_name')
    
    if req.method == 'POST' and 'submit' in req.POST:
        category = req.POST.get('category')
        image = req.FILES.get('image')

        data = addcategoryM(
            category=category,
            image=image
        )
        data.save()
        print("Category Added:", category)

    return render(req, "addcategory.html", {'user_name': user_name,'page': 'addcategory'})

def viewcategoryF(req):
    user_name = req.session.get('user_name')
    data = addcategoryM.objects.all()
    return render(req, "viewcategory.html", {'user_name':user_name, 'data':data, 'page': 'viewcategory'})

def deletecatF(req, id):
    data = addcategoryM.objects.get(id=id)
    if data.image:
        image_path = os.path.join(settings.MEDIA_ROOT, str(data.image))
        if os.path.exists(image_path):
            os.remove(image_path)

    data.delete()
    return redirect('/viewcategory')

def editcatF(req, id):
    user_name = req.session.get('user_name')
    data = addcategoryM.objects.get(id=id)

    if req.method == 'POST':
        data.category = req.POST['category']

        if 'image' in req.FILES:
            if data.image:
                old_path = os.path.join(settings.MEDIA_ROOT, str(data.image))
                if os.path.exists(old_path):
                    os.remove(old_path)
            data.image = req.FILES['image']

        data.save()
        return redirect('/viewcategory')

    return render(req, 'addcategory.html', {'data': data, 'user_name': user_name})

def addsubCF(req):
    user_name = req.session.get('user_name')
    categories = addcategoryM.objects.all()

    if req.method == 'POST':
        category_id = req.POST.get('category')
        subcategory_name = req.POST.get('subcategory_name')
        image = req.FILES.get('image')

        if category_id and subcategory_name and image:
            selected_category = addcategoryM.objects.get(id=category_id)
            new_sub = SubCategoryM(
                category=selected_category,
                subcategory_name=subcategory_name,
                image=image
            )
            new_sub.save()
            return redirect('/viewsubcategory')

    return render(req, "addsubC.html", {'user_name': user_name, 'categories': categories})

def viewsubcategoryF(req):
    user_name = req.session.get('user_name')
    subcategories = SubCategoryM.objects.select_related('category').all()
    return render(req, "viewsubcategory.html", {'data': subcategories, 'user_name': user_name})

def editsubCF(req, id):
    user_name = req.session.get('user_name')
    subcat = SubCategoryM.objects.get(id=id)
    categories = addcategoryM.objects.all()

    if req.method == 'POST':
        category_id = req.POST.get('category')
        subcategory_name = req.POST.get('subcategory_name')
        image = req.FILES.get('image')

        if category_id:
            subcat.category = addcategoryM.objects.get(id=category_id)

        if subcategory_name:
            subcat.subcategory_name = subcategory_name

        if image:
            if subcat.image:
                old_path = os.path.join(settings.MEDIA_ROOT, str(subcat.image))
                if os.path.exists(old_path):
                    os.remove(old_path)
            subcat.image = image

        subcat.save()
        return redirect('/viewsubcategory')

    return render(req, "addsubC.html", {'user_name': user_name,'categories': categories,'data': subcat })

def addplantF(req):
    user_name = req.session.get('user_name')

    if req.method == 'POST' and 'submit' in req.POST:
        image = req.FILES.get('image')
        pname = req.POST.get('pname')
        pprice = req.POST.get('pprice')

        data = addplantM(
            image=image,
            pname=pname,
            pprice=pprice,
        )
        data.save()
        print("data saved...")
    return render(req, "addplant.html", {'user_name': user_name, 'page': 'addplant'})

def viewplantF(req):
    user_name = req.session.get('user_name')
    data1 = addplantM.objects.all()
    return render(req, "viewplant.html", {'user_name': user_name, 'data1': data1, 'page': 'viewplant'})

def deleteplantF(req, id):
    data1 = addplantM.objects.get(id=id)
    if data1.image:
        image_path = os.path.join(settings.MEDIA_ROOT, str(data1.image))
        if os.path.exists(image_path):
            os.remove(image_path)

    data1.delete()
    return redirect('/viewplant')

def editplantF(req, id):
    user_name = req.session.get('user_name')
    data1 = addplantM.objects.get(id=id)

    if req.method == 'POST':
        data1.pname = req.POST['pname']
        data1.pprice = req.POST['pprice']

        if 'image' in req.FILES:
            if data1.image:
                old_path = os.path.join(settings.MEDIA_ROOT, str(data1.image))
                if os.path.exists(old_path):
                    os.remove(old_path)
            data1.image = req.FILES['image']

        data1.save()
        return redirect('/viewplant')

    return render(req, 'addplant.html', {'data1': data1, 'user_name': user_name})
