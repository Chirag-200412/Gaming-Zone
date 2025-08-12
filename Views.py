def contact_import(request):
    if request.method == 'POST' and request.FILES['file']: 
        form = ContactImportForm(request.POST,request.FILES)

        if form.is_valid():
            post_result = form.save(commit=True)

            return redirect("/contacts/")
    else:
        form = ContactImportForm()
        
    return render(request,'contact_import_form.html',{
        'form': form
})
