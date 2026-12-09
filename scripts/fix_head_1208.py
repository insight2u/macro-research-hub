import sys,re
B='https://insight2u.github.io/macro-research-hub/'
for fn in sys.argv[1:]:
    s=open(fn,encoding='utf-8').read(); u=B+fn
    add=''
    if 'property="og:type"' not in s: add+='<meta property="og:type" content="article">'
    if 'property="og:url"' not in s: add+='<meta property="og:url" content="%s">'%u
    if 'rel="canonical"' not in s: add+='<link rel="canonical" href="%s">'%u
    s=s.replace('</head>',add+'</head>',1)
    if 'og:image:width' not in s: add2='<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'; s=s.replace('</head>',add2+'</head>',1)
    if 'og:image:type' not in s: s=s.replace('</head>','<meta property="og:image:type" content="image/jpeg"></head>',1)
    open(fn,'w',encoding='utf-8').write(s); print(fn,'head ok')
