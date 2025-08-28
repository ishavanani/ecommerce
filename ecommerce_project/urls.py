"""
URL configuration for ecommerce_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from userapp.views import indexF, aboutF, blogF, cartF, checkoutF, contactF, portfolioF, shopF, shopdetailsF, single_portfolioF, single_postF, remove_from_cart, update_cart_quantity
from adminapp.views import registerF, loginF, dashboard, logoutF, addcategoryF, viewcategoryF, deletecatF, editcatF, addsubCF, viewsubcategoryF, editsubCF, addplantF, viewplantF,deleteplantF, editplantF

urlpatterns = [
    path('admin/', admin.site.urls),
    path('index/', indexF, name='index'),
    path('about/', aboutF, name='about'),
    path('blog/', blogF, name='blog'),
    path('cart/', cartF, name='cart'),
    path('checkout/', checkoutF, name='checkout'),
    path('contact/', contactF, name='contact'),
    path('portfolio/', portfolioF, name='portfolio'),
    path('shop/', shopF, name='shop'),
    path('shopdetails/<int:id>/', shopdetailsF, name='shopdetails'),
    path('singleportfolio/', single_portfolioF, name='singleportfolio'),
    path('singlepost/', single_postF, name='singlepost'),
    path('remove/<int:id>/', remove_from_cart, name='remove_from_cart'),
    path('update_cart/<int:pid>/', update_cart_quantity, name='update_cart'),


    path('register/', registerF, name='register'),
    path('login/', loginF, name='login'),
    path('dashboard/', dashboard, name='dashboard'),
    path('logout/', logoutF, name='logout'),
    path('addcategory/', addcategoryF, name='addcategory'),
    path('viewcategory/', viewcategoryF, name='viewcategory'),
    path('del/<int:id>/', deletecatF, name='deletecat'),
    path('edit/<int:id>/', editcatF, name='editcat'),
    path('addsubcategory/', addsubCF, name='addsubcategory'),
    path('viewsubcategory/', viewsubcategoryF, name='viewsubcategory'),
    path('editsubcategory/<int:id>/', editsubCF, name='editsubC'),
    path('addplant/', addplantF, name='addplant'),
    path('viewplant/', viewplantF, name='viewplant'),
    path('delplant/<int:id>/', deleteplantF, name='deleteplant'),
    path('editplant/<int:id>/', editplantF, name='editplant'),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)