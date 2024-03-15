from pypdf import PdfReader

def pdf_get_anchors(reader):
    reader = PdfReader(reader)
    destinations = reader.named_destinations                    
    namedest=list();
    np = len(reader.pages)
    for PageNum in range(1,np+1) :
        ThisPage = reader.pages[PageNum-1]
        PageTop = ThisPage['/MediaBox'][3]
        for name in destinations:
            ThisDest = destinations[name]
            ThisDestPage = ThisDest.page.get_object()
            if ThisDestPage == ThisPage:                        
                DownPage = (PageTop - ThisDest.top)/PageTop   
                Position = PageNum + DownPage                   
                namedest.append((name, PageNum, Position));                   
    return namedest, len(destinations), np

def pdf_print_anchors(namedest):
    for dest in namedest:
        name=dest[0]
        PageNum=dest[1]
        print (PageNum,name)

if __name__ == "__main__":                  
    namedest, NumDests, NumPages=pdf_get_anchors(open("test.pdf",'rb'))
    print("\n Page Name \n" )
    namedest.sort(key=lambda dest: dest[2])                      
    pdf_print_anchors(namedest)
    print("\nNumber of NamedDestinations: ", NumDests, "\nNumPages: ", NumPages)