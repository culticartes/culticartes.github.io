from remotezip import RemoteZip
import sys,requests
u=requests.head('https://archive.org/download/musopen-dvd/Musopen-DVD.zip',allow_redirects=True,timeout=40).url
with RemoteZip(u) as z:
    if len(sys.argv)<2:
        for i in z.infolist():
            if i.file_size>1e5: print(i.filename[:130],i.file_size//1000000,'Mo')
    else:
        for n in sys.argv[1:]: z.extract(n,'son'); print('ok',n)
