import os
import json
import time
import logging
import tempfile
import threading
from datetime import datetime
import telebot
from telebot.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)

logging.basicConfig(
    level=logging.WARNING,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

# ======================================================
# ⚙️  الإعدادات الأساسية — سهل التعديل للمبتدئين
# ======================================================

TOKEN    = os.environ.get("TELEGRAM_BOT_TOKEN", "")
ADMIN_ID = int(os.environ.get("ADMIN_TELEGRAM_ID", "0"))

# معلومات المصمم — عدّل هنا
DESIGNER_NAME = "Mo Fat7ali"
DESIGNER_USERNAME = "@Mo_Fat7ali"
DESIGNER_CHANNEL = "https://t.me/Mo_Fat7ali"
DESIGNER_BIO = "مصمم البوت ومطوّره — تواصل معي مباشرةً على تيليجرام."

# قناتنا وبوتاتنا — عدّل هنا
OUR_BOTS = [
    ("🖥️ بوت مادة تنظيم الحاسبات", "https://t.me/coccttbot"),
    ("💡 بوت مادة الأنظمة الرقمية", "https://t.me/digitalccttbot"),
    ("📐 بوت مادة الرياضة 1", "https://t.me/Calc1CCTTbot"),
    ("💻 بوت لغة C التعليمي", "https://t.me/BarmajaCbot"),
]

# اسم المؤسسة
ORG_NAME = "🏢 حسيبات تيك | Hisabat Tech"

# رابط تحميل Code::Blocks
CODEBLOCKS_LINK = "https://www.codeblocks.org/downloads/binaries/"


# مسار صورة الترحيب (ضع الصورة داخل مجلد files/)
WELCOME_IMAGE = "files/welcome.jpg"

# مسار ملف المنهج PDF
PDF_CURRICULUM = "files/curriculum.pdf"

# ======================================================
# 📝 أسئلة الامتحانات — كلية تقنيات الحاسوب + مركز بيتا
# ======================================================

EXAM_QUESTIONS = [
    # ── كلية تقنيات الحاسوب – غوط الشعال ──────────────────────────────────
    {
        "title": "س١ — طباعة أعداد متتالية",
        "source": "📚 كلية تقنيات الحاسوب",
        "question": (
            "اكتب برنامج يقوم بطباعة الأعداد التالية:\n"
            "1\n"
            "12\n"
            "123\n"
            "1234"
        ),
        "solution": (
            "#include<iostream.h>\n"
            "#include<stdio.h>\n"
            "void main()\n"
            "{\n"
            "int i,k;\n"
            "for(i=1;i<=4;i++)\n"
            "{\n"
            "for(k=1;k<=i;k++)\n"
            '  printf("%d",k);\n'
            'printf("\\n");\n'
            "}\n"
            "}"
        ),
    },
    {
        "title": "س٢ — إيجاد ناتج سلسلة (for)",
        "source": "📚 كلية تقنيات الحاسوب",
        "question": "اكتب برنامج لإيجاد ناتج السلسلة التالية:\nS = (3/1+1) + (3/2+2) + (3/3+3) + ... + (3/m+m)",
        "solution": (
            "#include<iostream.h>\n"
            "#include<stdio.h>\n"
            "void main()\n"
            "{\n"
            "int i,m; float s=0.0;\n"
            'scanf("%d",&m);\n'
            "for(i=1;i<=m;i++)\n"
            "  s=s+((3.0/i)+i);\n"
            'printf("s=%f",s);\n'
            "}"
        ),
    },
    {
        "title": "س٣ — إيجاد معادلة (while)",
        "source": "📚 كلية تقنيات الحاسوب",
        "question": "باستخدام جملة while اكتب برنامج لإيجاد قيمة للمعادلة التالية وطباعة الناتج:\nS = (x²/1) + (x²/2) + ... + (x²/n)",
        "solution": (
            "#include<iostream.h>\n"
            "#include<stdio.h>\n"
            "void main()\n"
            "{\n"
            "int i,x,n; float s1=0.0;\n"
            'scanf("%d%d",&x,&n);\n'
            "i=1;\n"
            "while(i<=n)\n"
            "{\n"
            "  s1=s1+((x*x*1.0)/i);\n"
            "  i++;\n"
            "}\n"
            'printf("s1=%f",s1);\n'
            "}"
        ),
    },
    {
        "title": "س٤ — إيجاد z1",
        "source": "📚 كلية تقنيات الحاسوب",
        "question": "اكتب برنامج لإيجاد z1 ثم طباعة الناتج للمعادلة التالية:\nz1 = (1×x)/1! + (2×x)/2! + ... + (n×x)/n!",
        "solution": (
            "#include<iostream.h>\n"
            "#include<stdio.h>\n"
            "void main()\n"
            "{\n"
            "int i,x,n; long f=1; double z1;\n"
            'scanf("%d%d",&x,&n);\n'
            "for(i=1;i<=n;i++)\n"
            "{\n"
            "  f=f*i;\n"
            "  z1=z1+(1.0*i*x)/f;\n"
            "}\n"
            'printf("z1=%f",z1);\n'
            "}"
        ),
    },
    {
        "title": "س٥ — طباعة شكل هرمي",
        "source": "📚 كلية تقنيات الحاسوب",
        "question": (
            "اكتب برنامج لطباعة الشكل التالي:\n"
            "55555\n"
            "4444\n"
            "333\n"
            "22\n"
            "1"
        ),
        "solution": (
            "#include<iostream.h>\n"
            "#include<stdio.h>\n"
            "void main()\n"
            "{\n"
            "int i,k;\n"
            "for(i=5;i>=1;i--)\n"
            "{\n"
            "  for(k=1;k<=i;k++)\n"
            '    printf("%d",i);\n'
            '  printf("\\n");\n'
            "}\n"
            "}"
        ),
    },
    {
        "title": "س٦ — حساب سلسلة بالمضروب",
        "source": "📚 كلية تقنيات الحاسوب",
        "question": "اكتب برنامج لحساب السلسلة التالية:\ny = (x-1)/1 - (x-1)²/2 + (x-1)³/3 - ... حتى n حد",
        "solution": (
            "#include<iostream.h>\n"
            "#include<stdio.h>\n"
            "void main()\n"
            "{\n"
            "int i,x,n; float y=0.0,f=1.0;\n"
            'scanf("%d%d",&x,&n);\n'
            "for(i=1;i<=n;i++)\n"
            "{\n"
            "  f=f*(x-1);\n"
            "  if(i%2==0)\n"
            "    y=y-(f/i);\n"
            "  else\n"
            "    y=y+(f/i);\n"
            "}\n"
            'printf("y=%f",y);\n'
            "}"
        ),
    },
    {
        "title": "س٧ — سلسلة تجميع (Σ)",
        "source": "📚 كلية تقنيات الحاسوب",
        "question": "اكتب برنامج لحساب ناتج السلسلة التالية:\nS = Σ (i+2)/(2i-1)  من i=1 إلى n",
        "solution": (
            "#include<iostream.h>\n"
            "#include<stdio.h>\n"
            "void main()\n"
            "{\n"
            "int i,n; float s=0.0;\n"
            'scanf("%d",&n);\n'
            "for(i=1;i<=n;i++)\n"
            "  s=s+(i+2.0)/(2.0*i-1);\n"
            'printf("s=%f",s);\n'
            "}"
        ),
    },
    {
        "title": "س٨ — سلسلة متناوبة (do while)",
        "source": "📚 كلية تقنيات الحاسوب",
        "question": "باستخدام جملة do while اكتب برنامج لإيجاد قيمة السلسلة التالية:\nS = 1 - 2 + 3 - 4 + 5 - … + N",
        "solution": (
            "#include<iostream.h>\n"
            "#include<stdio.h>\n"
            "void main()\n"
            "{\n"
            "int i=1,s=0,n;\n"
            'scanf("%d",&n);\n'
            "do\n"
            "{\n"
            "  if(i%2==0)\n"
            "    s=s-i;\n"
            "  else\n"
            "    s=s+i;\n"
            "  i++;\n"
            "}while(i<=n);\n"
            'printf("s=%d",s);\n'
            "}"
        ),
    },
    {
        "title": "س٩ — دالة فرعية (y = 2x³z²)",
        "source": "📚 كلية تقنيات الحاسوب",
        "question": "باستخدام الدوال الفرعية الغير جاهزة اكتب برنامج لإيجاد قيمة المعادلة التالية:\ny = 2x³z²\nاحسب القيمة داخل الدالة ثم اطبعها في البرنامج الرئيسي.",
        "solution": (
            "#include<iostream.h>\n"
            "#include<stdio.h>\n"
            "#include<math.h>\n"
            "long swedan(int x,int z);\n"
            "void main()\n"
            "{\n"
            "int x,z; long y;\n"
            'scanf("%d%d",&x,&z);\n'
            "y=swedan(x,z);\n"
            'printf("y=%ld",y);\n'
            "}\n"
            "long swedan(int x,int z)\n"
            "{\n"
            "int y;\n"
            "y=2*pow(x,3)*pow(z,2);\n"
            "return y;\n"
            "}"
        ),
    },
    {
        "title": "س١٠ — دالة فرعية (متوسط n عدد)",
        "source": "📚 كلية تقنيات الحاسوب",
        "question": "باستخدام الدوال الفرعية الغير جاهزة اكتب برنامج لإيجاد متوسط n من الأعداد وطباعة الناتج في البرنامج الرئيسي.",
        "solution": (
            "#include<iostream.h>\n"
            "#include<stdio.h>\n"
            "float swedan(int n);\n"
            "void main()\n"
            "{\n"
            "int n; float avr;\n"
            'scanf("%d",&n);\n'
            "avr=swedan(n);\n"
            'printf("avr=%f",avr);\n'
            "}\n"
            "float swedan(int n)\n"
            "{\n"
            "float sum=0.0,avr;\n"
            "for(int i=1;i<=n;i++)\n"
            "  sum=sum+i;\n"
            "return avr=sum/n;\n"
            "}"
        ),
    },
    {
        "title": "س١١ — while متداخلة (أرقام متسلسلة)",
        "source": "📚 كلية تقنيات الحاسوب",
        "question": (
            "باستخدام جملة while المتداخلة اكتب برنامج يقوم بطباعة الأرقام التالية:\n"
            "12\n"
            "345\n"
            "6789"
        ),
        "solution": (
            "#include<iostream.h>\n"
            "#include<stdio.h>\n"
            "void main()\n"
            "{\n"
            "int i,k,j;\n"
            "k=1; i=1;\n"
            "while(i<=3)\n"
            "{\n"
            "  j=1;\n"
            "  while(j<=i+1)\n"
            "  {\n"
            '    printf("%i",k);\n'
            "    k++; j++;\n"
            "  }\n"
            '  printf("\\n");\n'
            "  i++;\n"
            "}\n"
            "}"
        ),
    },
    {
        "title": "س١٢ — switch (قيم y)",
        "source": "📚 كلية تقنيات الحاسوب",
        "question": (
            "باستخدام جملة switch اكتب برنامج لإيجاد قيم y ثم طباعتها:\n"
            "• y = 3x + 2x + 5  عندما x < 1\n"
            "• y = -2x + x      عندما x > 1\n"
            "• y = 5x + 3       عندما x = 1"
        ),
        "solution": (
            "#include<iostream.h>\n"
            "#include<stdio.h>\n"
            "void main()\n"
            "{\n"
            "int x,y;\n"
            'scanf("%d",&x);\n'
            "switch(x<1)\n"
            "{\n"
            '  case 1: y=3*x+2*x+5; printf("y=%d",y); break;\n'
            "  case 0: switch(x>1)\n"
            "  {\n"
            '    case 1: y=-2*x+x; printf("y=%d",y); break;\n'
            '    case 0: y=5*x+3;  printf("y=%d",y); break;\n'
            "  }\n"
            "}\n"
            "}"
        ),
    },
    {
        "title": "س١٣ — سلسلة مجموع (أعداد زوجية)",
        "source": "📚 كلية تقنيات الحاسوب",
        "question": "اكتب برنامج لحساب ناتج السلسلة التالية وطباعة الناتج:\nS = Σ 1/(i×x)  حيث i = 2, 4, 6, … n  (أعداد زوجية فقط)",
        "solution": (
            "#include<iostream.h>\n"
            "#include<stdio.h>\n"
            "void main()\n"
            "{\n"
            "int x,n,i; float s=0.0;\n"
            'scanf("%d%d",&x,&n);\n'
            "for(i=2;i<=n;i+=2)\n"
            "  s=s+(1.0/(i*x));\n"
            'printf("s=%f",s);\n'
            "}"
        ),
    },
    {
        "title": "س١٤ — متسلسلة (do while)",
        "source": "📚 كلية تقنيات الحاسوب",
        "question": "باستخدام جملة do...while اكتب برنامج لإيجاد قيمة المتسلسلة التالية:\nS = Σ (i+1)/(2i+1)  من i=0 إلى n",
        "solution": (
            "#include<iostream.h>\n"
            "#include<stdio.h>\n"
            "void main()\n"
            "{\n"
            "int i,n; float s=0.0;\n"
            'scanf("%d",&n);\n'
            "i=0;\n"
            "do\n"
            "{\n"
            "  s=s+(i+1.0)/(2*i+1);\n"
            "  i++;\n"
            "}while(i<=n);\n"
            'printf("s=%f",s);\n'
            "}"
        ),
    },
    {
        "title": "س١٥ — طباعة شكل (+)",
        "source": "📚 كلية تقنيات الحاسوب",
        "question": (
            "باستخدام إحدى جمل التكرار اكتب برنامج لطباعة الشكل التالي:\n"
            "++++\n"
            "+++\n"
            "++\n"
            "+"
        ),
        "solution": (
            "#include<iostream.h>\n"
            "#include<stdio.h>\n"
            "void main()\n"
            "{\n"
            "int i,k;\n"
            "for(i=4;i>=1;i--)\n"
            "{\n"
            "  for(k=1;k<=i;k++)\n"
            '    printf("+");\n'
            '  printf("\\n");\n'
            "}\n"
            "}"
        ),
    },
    {
        "title": "س١٦ — while + switch + if (عددان)",
        "source": "📚 كلية تقنيات الحاسوب",
        "question": (
            "باستخدام جملة while اكتب برنامج يقرأ عددين صحيحين ويستخدم عداد التكرار من a إلى c مع switch و if ليقوم بالتالي:\n"
            "• a: أصغر عدد من العددين\n"
            "• b: ترتيب العددين تنازلياً\n"
            "• c: متوسط العددين"
        ),
        "solution": (
            "#include<iostream.h>\n"
            "#include<stdio.h>\n"
            "void main()\n"
            "{\n"
            "int x,y,temp,sum,mini; float avr; char i;\n"
            'printf("Enter X and Y Please\\n");\n'
            'scanf("%d%d",&x,&y);\n'
            "i='a';\n"
            "while(i<='c')\n"
            "{\n"
            "  if(i=='a')\n"
            "  {\n"
            '    printf("a ==> ");\n'
            "    switch(x<y)\n"
            "    {\n"
            '      case 1: mini=x; printf("mini=%d\\n",mini); break;\n'
            '      case 0: mini=y; printf("mini=%d\\n",mini); break;\n'
            "    }\n"
            "  } else if(i=='b')\n"
            "  {\n"
            "    if(x<y){ temp=x; x=y; y=temp; }\n"
            '    printf("b ==> %d  %d\\n",x,y);\n'
            "  } else if(i=='c')\n"
            "  {\n"
            "    avr=(x+y)/2.0;\n"
            '    printf("c ==> avr=%f",avr);\n'
            "  }\n"
            "  i++;\n"
            "}\n"
            "}"
        ),
    },
    {
        "title": "س١٧ — إيجاد P = n! / (n-m)! (do while)",
        "source": "📚 كلية تقنيات الحاسوب",
        "question": "باستخدام جملة do while اكتب برنامج لإيجاد قيمة p حسب المعادلة التالية مع التأكد بأن n > m:\nP = n! / (n-m)!",
        "solution": (
            "#include<iostream.h>\n"
            "#include<stdio.h>\n"
            "void main()\n"
            "{\n"
            "int i,n,m,z,k; long x=1,y=1; double p;\n"
            'printf("Enter Value of n and m\\n");\n'
            'scanf("%d%d",&n,&m);\n'
            "if(n>m)\n"
            "{\n"
            "  i=1;\n"
            "  do{ x=x*i; i++; }while(i<=n);\n"
            "  z=n-m; k=1;\n"
            "  do{ y=y*k; k++; }while(k<=z);\n"
            "  p=x/y;\n"
            '  printf("p=%f",p);\n'
            "}\n"
            'else printf("*** Error ***");\n'
            "}"
        ),
    },
    {
        "title": "س١٨ — مصفوفة أحادية (ضرب فردي + أكبر وأصغر)",
        "source": "📚 كلية تقنيات الحاسوب",
        "question": (
            "اكتب برنامج لقراءة مصفوفة ذات بعد واحد بها أربعة قيم، المطلوب:\n"
            "١. ضرب كل عناصر المصفوفة الفردية في متغير m يتم إدخاله\n"
            "٢. طباعة أعلى وأقل قيمة في هذه المصفوفة ومكان وجودها"
        ),
        "solution": (
            "#include<iostream.h>\n"
            "#include<stdio.h>\n"
            "void main()\n"
            "{\n"
            "int a[4],m,mini,max,i,p_max=0,p_mini=0;\n"
            'printf("Enter m Please\\n");\n'
            'scanf("%d",&m);\n'
            'printf("Enter the matrix elements please\\n");\n'
            "for(i=0;i<=3;i++)\n"
            '  scanf("%d",&a[i]);\n'
            "for(i=0;i<=3;i++)\n"
            "  if(a[i]%2!=0) a[i]*=m;\n"
            "mini=a[0]; max=a[0];\n"
            "for(i=0;i<=3;i++)\n"
            "  if(mini>a[i]){ mini=a[i]; p_mini=i; }\n"
            "for(i=0;i<=3;i++)\n"
            "  if(max<a[i]){ max=a[i]; p_max=i; }\n"
            "for(i=0;i<=3;i++)\n"
            '  printf("%d ",a[i]);\n'
            'printf("\\nmax=%d ==> a[%d]\\nmini=%d ==> a[%d]",max,p_max,mini,p_mini);\n'
            "}"
        ),
    },
    {
        "title": "س١٩ — مصفوفة (حذف من النص)",
        "source": "📚 كلية تقنيات الحاسوب",
        "question": "مسألة إضافية — راجع ملف الأسئلة الأصلي للتفاصيل الكاملة.",
        "solution": "// راجع ملف PDF الأصلي",
    },
    {
        "title": "س٢٠ — حساب معادلة (مضروب متداخل)",
        "source": "📚 كلية تقنيات الحاسوب",
        "question": "اكتب برنامج لحساب المعادلة التالية:\nsum = Σ i^(i+1)  من i=2 إلى n",
        "solution": (
            "#include<iostream.h>\n"
            "#include<stdio.h>\n"
            "void main()\n"
            "{\n"
            "int i,k,n; long sum=0,f;\n"
            "cin>>n;\n"
            "for(i=2;i<=n;i++)\n"
            "{\n"
            "  f=1;\n"
            "  for(k=1;k<=i+1;k++)\n"
            "    f=f*i;\n"
            "  sum=sum+f;\n"
            "}\n"
            'printf("sum=%ld",sum);\n'
            "}"
        ),
    },
    {
        "title": "س٢١ — مصفوفة (العنصر الأوسط)",
        "source": "📚 كلية تقنيات الحاسوب",
        "question": (
            "اكتب برنامج لقراءة مصفوفة ذات بعد واحد بها n عنصر ثم اطبع:\n"
            "• العنصر الأوسط إذا كان عدد عناصر المصفوفة فردياً\n"
            "• المتوسط الحسابي للعنصرين الأوسطين إذا كان العدد زوجياً"
        ),
        "solution": (
            "#include<iostream.h>\n"
            "#include<stdio.h>\n"
            "void main()\n"
            "{\n"
            "int swedan[20],i,m,v,vs,sum; float avr;\n"
            'printf("Enter a value of m please\\n");\n'
            'scanf("%d",&m);\n'
            'printf("Enter the matrix elements please\\n");\n'
            "for(i=0;i<m;i++)\n"
            '  scanf("%d",&swedan[i]);\n'
            "if(m%2==0)\n"
            "{\n"
            "  v=m/2; vs=v-1;\n"
            "  avr=(swedan[vs]+swedan[v])/2.0;\n"
            '  printf("avr=%f\\n",avr);\n'
            "} else {\n"
            "  v=m/2;\n"
            '  printf("swedan[%d]=%d",v,swedan[v]);\n'
            "}\n"
            "}"
        ),
    },
    {
        "title": "س٢٢ — مصفوفة ثنائية 4×4 (قطر + مجموع صف)",
        "source": "📚 كلية تقنيات الحاسوب",
        "question": (
            "اكتب برنامج لقراءة مصفوفة a ذات بعد ثنائي (4×4) ثم:\n"
            "١. خزّن عناصر القطر الرئيسي في مصفوفة جديدة b\n"
            "٢. أوجد أصغر عنصر في المصفوفة b\n"
            "٣. أوجد مجموع عناصر الصف الثالث في المصفوفة b"
        ),
        "solution": (
            "#include<iostream.h>\n"
            "#include<stdio.h>\n"
            "void main()\n"
            "{\n"
            "int a[4][4],b[4],i,k,mini,sum=0;\n"
            'printf("Enter the matrix elements please\\n");\n'
            "for(i=0;i<4;i++)\n"
            "  for(k=0;k<4;k++)\n"
            '    scanf("%d",&a[i][k]);\n'
            "for(i=0;i<4;i++)\n"
            "  for(k=0;k<4;k++)\n"
            "    if(i==k) b[i]=a[i][k];\n"
            "mini=b[0];\n"
            "for(i=0;i<4;i++)\n"
            "  if(mini>b[i]) mini=b[i];\n"
            "for(i=0;i<4;i++)\n"
            "  sum=sum+a[2][i];\n"
            'printf("\\nmini=%d sum=%d\\n",mini,sum);\n'
            "for(i=0;i<4;i++)\n"
            '  printf("%d ",b[i]);\n'
            "}"
        ),
    },
    {
        "title": "س٢٣ — مصفوفة a[5] ترتيب تصاعدي + دالة ضرب",
        "source": "📚 كلية تقنيات الحاسوب",
        "question": (
            "اكتب برنامج لقراءة مصفوفة a[5] ثم:\n"
            "١. رتّب عناصرها ترتيباً تصاعدياً في البرنامج الرئيسي\n"
            "٢. استخدم دالة غير فارغة لإيجاد حاصل ضرب عناصر المصفوفة وطباعة الناتج في الدالة"
        ),
        "solution": (
            "#include<iostream.h>\n"
            "#include<stdio.h>\n"
            "swedan(int a[5]);\n"
            "void main()\n"
            "{\n"
            "int a[5],i,k,temp;\n"
            "for(i=0;i<=4;i++)\n"
            '  scanf("%d",&a[i]);\n'
            "for(i=0;i<=4;i++)\n"
            "  for(k=0;k<=4;k++)\n"
            "    if(a[i]<a[k]){ temp=a[i]; a[i]=a[k]; a[k]=temp; }\n"
            "for(i=0;i<=4;i++)\n"
            '  printf("%d\\n",a[i]);\n'
            "swedan(a);\n"
            "}\n"
            "swedan(int a[5])\n"
            "{\n"
            "long f=1;\n"
            "for(int i=0;i<=4;i++)\n"
            "  f=f*a[i];\n"
            'printf("f=%ld",f);\n'
            "}"
        ),
    },
    {
        "title": "س٢٤ — مصفوفة 2×2 + switch (قطر + متوسط)",
        "source": "📚 كلية تقنيات الحاسوب",
        "question": (
            "اكتب برنامج لإدخال المصفوفة a بها صفان وعمودان ثم باستخدام switch أوجد:\n"
            "١. مجموع عناصر القطر الرئيسي\n"
            "٢. متوسط العناصر الواقعة في حالة i+j=1"
        ),
        "solution": (
            "#include<iostream.h>\n"
            "#include<stdio.h>\n"
            "void main()\n"
            "{\n"
            "int a[2][2],i,j,sum1=0,sum2=0; float avr;\n"
            "for(i=0;i<2;i++)\n"
            "  for(j=0;j<2;j++)\n"
            '    scanf("%d",&a[i][j]);\n'
            "for(i=0;i<2;i++)\n"
            "  for(j=0;j<2;j++)\n"
            "    switch(i==j)\n"
            "    {\n"
            "      case 1: sum1=sum1+a[i][j]; break;\n"
            "      case 0: switch(i+j==1)\n"
            "      {\n"
            "        case 1: sum2=sum2+a[i][j]; break;\n"
            "      }\n"
            "    }\n"
            "avr=sum2/2.0;\n"
            'printf("sum1=%d avr=%f",sum1,avr);\n'
            "}"
        ),
    },
    {
        "title": "س٢٥ — مصفوفة a[3][3] (استبدال صفوف + أكبر مجموع)",
        "source": "📚 كلية تقنيات الحاسوب",
        "question": (
            "اكتب برنامج لقراءة مصفوفة a[3][3] ثم أوجد الآتي:\n"
            "١. استبدل عناصر الصف الأول مع الثالث\n"
            "٢. مجموع كل صف في مصفوفة ذات بعد واحد ثم احسب أكبر قيمة فيها"
        ),
        "solution": (
            "#include<iostream.h>\n"
            "#include<stdio.h>\n"
            "void main()\n"
            "{\n"
            "int a[3][3],i,k,b[3],sum,max,temp;\n"
            "for(i=0;i<=2;i++)\n"
            "  for(k=0;k<=2;k++)\n"
            "  {\n"
            '    scanf("%d",&a[i][k]);\n'
            "    temp=a[0][k]; a[0][k]=a[2][k]; a[2][k]=temp;\n"
            "  }\n"
            "for(i=0;i<=2;i++)\n"
            "{\n"
            "  sum=0;\n"
            "  for(k=0;k<=2;k++) sum=sum+a[i][k];\n"
            "  b[i]=sum;\n"
            "}\n"
            "max=b[0];\n"
            "for(i=0;i<=2;i++)\n"
            "  if(max<b[i]) max=b[i];\n"
            'printf("max=%d",max);\n'
            "}"
        ),
    },
    {
        "title": "س٢٦ — قراءة حرف وطباعة رقم الهاتف",
        "source": "📚 كلية تقنيات الحاسوب",
        "question": (
            "اكتب برنامج لقراءة حرف مطابق لما هو موجود على النقال ويطبع الرقم المطابق للحرف:\n"
            "2=ABC  3=DEF  4=GHI  5=JKL\n"
            "6=MNO  7=PRS  8=TUV  9=WXY\n"
            "ولا توجد أرقام مطابقة للحروف Q, Z"
        ),
        "solution": (
            "#include<iostream.h>\n"
            "#include<stdio.h>\n"
            "void main()\n"
            "{\n"
            "char c;\n"
            'scanf("%c",&c);\n'
            "switch(c)\n"
            "{\n"
            "  case 'A': case 'B': case 'C': printf(\"2\"); break;\n"
            "  case 'D': case 'E': case 'F': printf(\"3\"); break;\n"
            "  case 'G': case 'H': case 'I': printf(\"4\"); break;\n"
            "  case 'J': case 'K': case 'L': printf(\"5\"); break;\n"
            "  case 'M': case 'N': case 'O': printf(\"6\"); break;\n"
            "  case 'P': case 'R': case 'S': printf(\"7\"); break;\n"
            "  case 'T': case 'U': case 'V': printf(\"8\"); break;\n"
            "  case 'W': case 'X': case 'Y': printf(\"9\"); break;\n"
            "  default: printf(\"No matching number\");\n"
            "}\n"
            "}"
        ),
    },
    {
        "title": "س٢٧ — دالة sum_fun (سلسلة متناوبة)",
        "source": "📚 كلية تقنيات الحاسوب",
        "question": "اكتب برنامج يستدعي الدالة sum_fun التي تحسب مجموع حدود المتسلسلة التالية حيث يُقرأ n في البرنامج الرئيسي:\nS = 4/1 - 4/3 + 4/5 - 4/7 + ...",
        "solution": (
            "#include<iostream.h>\n"
            "#include<stdio.h>\n"
            "float sum_fun(int n);\n"
            "void main()\n"
            "{\n"
            "int n; float s;\n"
            "cin>>n;\n"
            "s=sum_fun(n);\n"
            'printf("s=%f",s);\n'
            "}\n"
            "float sum_fun(int n)\n"
            "{\n"
            "int i=1,t=1; float sum=0.0;\n"
            "for(i=1;i<=n;i+=2)\n"
            "{\n"
            "  sum=sum+(4.0/(i*t));\n"
            "  t=-1*t;\n"
            "}\n"
            "return sum;\n"
            "}"
        ),
    },
    {
        "title": "س٢٨ — دالة swedan (سلسلة مع مضروب)",
        "source": "📚 كلية تقنيات الحاسوب",
        "question": "اكتب برنامج باستخدام دالة لحساب السلسلة التالية:\nS = 1 - x²/2! + x³/3! - x⁴/4! + ...",
        "solution": (
            "#include<iostream.h>\n"
            "#include<stdio.h>\n"
            "#include<math.h>\n"
            "swedan();\n"
            "void main()\n"
            "{\n"
            "swedan();\n"
            "}\n"
            "swedan()\n"
            "{\n"
            "int x,n,i; float s=1.0; long f=1;\n"
            'scanf("%d%d",&x,&n);\n'
            "i=1;\n"
            "while(i<=n)\n"
            "{\n"
            "  f*=(i+1.0);\n"
            "  if(i%2!=0)\n"
            "    s=s-(pow(x,i)/f);\n"
            "  else\n"
            "    s=s+(pow(x,i)/f);\n"
            "  i++;\n"
            "}\n"
            'printf("s=%f",s);\n'
            "}"
        ),
    },
    # ── مركز بيتا للتدريب — امتحان نصفي ────────────────────────────────────
    {
        "title": "بيتا س١ — طباعة نجوم",
        "source": "🏫 مركز بيتا للتدريب",
        "question": "اكتب برنامج يقوم بطباعة النتائج التالية:\n***************************",
        "solution": (
            "#include<stdio.h>\n"
            "void main()\n"
            "{\n"
            "int i;\n"
            "for(i=1;i<=27;i++)\n"
            '  printf("*");\n'
            "}"
        ),
    },
    {
        "title": "بيتا س٢ — تتبع switch وتحويله لـ if",
        "source": "🏫 مركز بيتا للتدريب",
        "question": (
            "تتبّع البرنامج وأوجد مخرجاته، ثم حوّله إلى جملة if بشرط عدم تغيير النواتج:\n\n"
            "int i,m=0,c=0,k=0;\n"
            "for(i=1;i<=5;i++)\n"
            "  switch(i){\n"
            "    case 1: c++;\n"
            "    case 3: k++;\n"
            "    default: m++;\n"
            "  }\n"
            'printf("m=%i\\nc=%i\\nk=%i",m,c,k);'
        ),
        "solution": (
            "// الناتج:\n"
            "// m=5  c=1  k=2\n\n"
            "// التحويل إلى if:\n"
            "int i,m=0,c=0,k=0;\n"
            "for(i=1;i<=5;i++)\n"
            "{\n"
            "  if(i==1){ c++; k++; m++; }\n"
            "  else if(i==3){ k++; m++; }\n"
            "  else { m++; }\n"
            "}\n"
            'printf("m=%i\\nc=%i\\nk=%i",m,c,k);'
        ),
    },
    {
        "title": "بيتا س٣ — تتبع حلقة for",
        "source": "🏫 مركز بيتا للتدريب",
        "question": (
            "تتبّع البرنامج وأوجد مخرجاته:\n\n"
            "int i,c=0;\n"
            "for(i=1;i<=5;i++);\n"
            "  c-=1;\n"
            'printf("%i",c);'
        ),
        "solution": (
            "// الناتج: -1\n\n"
            "// السبب: الفاصلة المنقوطة بعد for تجعل جسم الحلقة فارغاً\n"
            "// لذلك تنفّذ c-=1 مرة واحدة فقط بعد انتهاء الحلقة\n"
            "// c = 0 - 1 = -1"
        ),
    },
    {
        "title": "بيتا س٤ — سلسلة المضاريب المتناوبة",
        "source": "🏫 مركز بيتا للتدريب",
        "question": "أوجد ناتج المتسلسلة التالية:\nS = 1! - 2 + 3! - 4 + 5! - 6 ... n! - (n+1)",
        "solution": (
            "#include<stdio.h>\n"
            "void main()\n"
            "{\n"
            "int i,n; long s=0,f;\n"
            'scanf("%d",&n);\n'
            "for(i=1;i<=n;i+=2)\n"
            "{\n"
            "  f=1;\n"
            "  for(int k=1;k<=i;k++) f*=k;\n"
            "  s=s+f;\n"
            "  if(i+1<=n) s=s-(i+1);\n"
            "}\n"
            'printf("s=%ld",s);\n'
            "}"
        ),
    },
    {
        "title": "بيتا س٥ — حساب صافي المرتب",
        "source": "🏫 مركز بيتا للتدريب",
        "question": (
            "موظف له 2750 دينار مرتب أساسي و30% علاوة تميز من المرتب الأساسي و40% علاوة مهنة من المرتب الأساسي.\n"
            "اكتب برنامج يحسب صافي المرتب بعد حساب ضريبة 3.5% إذا زاد إجمالي مرتبه عن 4500 دينار."
        ),
        "solution": (
            "#include<stdio.h>\n"
            "void main()\n"
            "{\n"
            "float basic=2750.0, tamayoz, mehna, total, net;\n"
            "tamayoz = basic * 0.30;\n"
            "mehna   = basic * 0.40;\n"
            "total   = basic + tamayoz + mehna;\n"
            "if(total > 4500)\n"
            "  net = total - (total * 0.035);\n"
            "else\n"
            "  net = total;\n"
            'printf("Total = %.2f\\nNet   = %.2f", total, net);\n'
            "}"
        ),
    },
    {
        "title": "بيتا س٦ — أكبر وأصغر وسط (50 عدد)",
        "source": "🏫 مركز بيتا للتدريب",
        "question": "اكتب برنامج يقرأ 50 عدداً صحيحاً ثم يوجد أصغر وأكبر عدد، ثم يحسب المتوسط الحسابي للعددين الأكبر والأصغر.",
        "solution": (
            "#include<stdio.h>\n"
            "void main()\n"
            "{\n"
            "int a[50],i,max,mini;\n"
            "float avr;\n"
            "for(i=0;i<50;i++)\n"
            '  scanf("%d",&a[i]);\n'
            "max=a[0]; mini=a[0];\n"
            "for(i=1;i<50;i++)\n"
            "{\n"
            "  if(a[i]>max) max=a[i];\n"
            "  if(a[i]<mini) mini=a[i];\n"
            "}\n"
            "avr=(max+mini)/2.0;\n"
            'printf("max=%d  mini=%d  avr=%f",max,mini,avr);\n'
            "}"
        ),
    },
    {
        "title": "بيتا س٧ — تتبع switch متداخل",
        "source": "🏫 مركز بيتا للتدريب",
        "question": (
            "تتبّع البرنامج وأوجد مخرجاته، ثم حوّله إلى جملة if:\n\n"
            "int i,c=0,k=0,m=1,j;\n"
            "for(i=1;i<=5;i++)\n"
            "  switch(i%3!=0){\n"
            "    case 1: switch(i%2==0){\n"
            "      case 1: c++; break;\n"
            "      case 0: for(j=1;j<=3;j++) m=m*i; break;\n"
            "    } break;\n"
            "    case 0: k++; break;\n"
            "  }\n"
            'printf("c=%i\\nm=%i\\nk=%i",c,m,k);'
        ),
        "solution": (
            "// تحليل كل قيمة لـ i:\n"
            "// i=1: 1%3!=0 → case1, 1%2==0 → case0: m=m*1=1  (j=1,2,3)\n"
            "// i=2: 2%3!=0 → case1, 2%2==0 → case1: c++  → c=1\n"
            "// i=3: 3%3==0 → case0: k++  → k=1\n"
            "// i=4: 4%3!=0 → case1, 4%2==0 → case1: c++  → c=2\n"
            "// i=5: 5%3!=0 → case1, 5%2==0 → case0: m=m*5*5*5=125\n\n"
            "// الناتج:\n"
            "// c=2  m=125  k=1"
        ),
    },
]

# ======================================================
# 📚 بيانات الكويزات
# ======================================================

QUIZZES = [
    {
        "question": "🧠 ما هو الناتج الصحيح للكود التالي؟\n\n```c\nint x = 5;\nprintf(\"%d\", x * 2);\n```",
        "options": ["5", "10", "2", "خطأ في الكود"],
        "answer": 1,
        "explanation": "✅ x = 5 و 5 × 2 = 10"
    },
    {
        "question": "🧠 أيّ منها يُعرِّف متغيّر صحيح في C؟",
        "options": ["int x = 5;", "integer x = 5;", "num x = 5;", "Int x = 5;"],
        "answer": 0,
        "explanation": "✅ الكلمة المحجوزة للأعداد الصحيحة في C هي int (بحروف صغيرة)"
    },
    {
        "question": "🧠 ما هي الدالة المستخدمة لطباعة النص في C؟",
        "options": ["print()", "echo()", "printf()", "cout"],
        "answer": 2,
        "explanation": "✅ printf() هي دالة الطباعة القياسية في لغة C"
    },
    {
        "question": "🧠 أيّ رمز يُنهي كل سطر أوامر في C؟",
        "options": [".", ":", ";", ","],
        "answer": 2,
        "explanation": "✅ الفاصلة المنقوطة ; إلزامية في نهاية كل جملة في C"
    },
    {
        "question": "🧠 ما هو نوع البيانات المناسب لتخزين رقم عشري مثل 3.14؟",
        "options": ["int", "char", "float", "bool"],
        "answer": 2,
        "explanation": "✅ float (أو double) لتخزين الأرقام العشرية"
    },
    {
        "question": "🧠 ما هو ناتج هذا الكود؟\n\n```c\nfor(int i=0; i<3; i++)\n    printf(\"%d \", i);\n```",
        "options": ["1 2 3", "0 1 2", "0 1 2 3", "1 2"],
        "answer": 1,
        "explanation": "✅ الحلقة تبدأ من 0 وتنتهي قبل 3، فالناتج: 0 1 2"
    },
    {
        "question": "🧠 ما وظيفة #include <stdio.h> في بداية البرنامج؟",
        "options": [
            "تعريف متغيرات عامة",
            "استيراد مكتبة الإدخال والإخراج",
            "تشغيل البرنامج",
            "تعليق على الكود"
        ],
        "answer": 1,
        "explanation": "✅ stdio.h هي مكتبة الإدخال/الإخراج القياسية التي تحتوي على printf وscanf"
    },
    {
        "question": "🧠 ما هو ناتج 10 % 3 في C؟",
        "options": ["3", "1", "0", "3.33"],
        "answer": 1,
        "explanation": "✅ العامل % يُعطي باقي القسمة: 10 ÷ 3 = 3 والباقي 1"
    },
]

# ======================================================
# 🔍 كويز الأخطاء والنواتج — Quiz 2
# ======================================================

QUIZ2_QUESTIONS = [
    {
        "question": (
            "❓ السؤال 1\n\n"
            "int x = 10;\n\n"
            "if(x = 5)\n"
            "{\n"
            "    printf(\"Correct\");\n"
            "}\n\n"
            "📌 ما الخطأ في الكود؟"
        ),
        "options": [
            "أ) ناقص فاصلة منقوطة | Missing semicolon",
            "ب) استعمال خاطئ للمقارنة | Wrong comparison operator",
            "ج) خطأ في printf | printf error",
            "د) لا يوجد خطأ | No error",
        ],
        "answer": "ب) استعمال خاطئ للمقارنة | Wrong comparison operator",
        "explanation": (
            "✅ الصواب: ب\n\n"
            "المشكلة في (x = 5) — هذا تعيين (assignment) وليس مقارنة.\n"
            "الصحيح هو (x == 5) للمقارنة."
        ),
    },
    {
        "question": (
            "❓ السؤال 2\n\n"
            "int i;\n\n"
            "for(i = 1; i <= 5; i--)\n"
            "{\n"
            "    printf(\"%d \", i);\n"
            "}\n\n"
            "📌 ما الخطأ في الكود؟"
        ),
        "options": [
            "أ) حلقة لا نهائية | Infinite loop",
            "ب) خطأ في printf | Wrong printf",
            "ج) ناقص أقواس | Missing brackets",
            "د) لا يوجد خطأ | No error",
        ],
        "answer": "أ) حلقة لا نهائية | Infinite loop",
        "explanation": (
            "✅ الصواب: أ\n\n"
            "i-- يُنقّص القيمة في كل دورة، مما يجعل الشرط i <= 5 صحيحاً دائماً.\n"
            "الصحيح هو i++ لتتصاعد القيمة."
        ),
    },
    {
        "question": (
            "❓ السؤال 3\n\n"
            "char name[5] = \"Ahmed\";\n\n"
            "printf(\"%s\", name);\n\n"
            "📌 ما الخطأ في الكود؟"
        ),
        "options": [
            "أ) حجم المصفوفة صغير | Array size too small",
            "ب) خطأ في printf | printf error",
            "ج) ناقص فاصلة منقوطة | Missing semicolon",
            "د) لا يوجد خطأ | No error",
        ],
        "answer": "أ) حجم المصفوفة صغير | Array size too small",
        "explanation": (
            "✅ الصواب: أ\n\n"
            "\"Ahmed\" تحتاج 6 خانات: 5 حروف + '\\0' (المحرف الصفري في النهاية).\n"
            "الصحيح: char name[6] = \"Ahmed\";"
        ),
    },
    {
        "question": (
            "❓ السؤال 4\n\n"
            "int x = 3;\n"
            "int y = 2;\n\n"
            "printf(\"%d\", x + y * 2);\n\n"
            "📌 ما ناتج الكود؟"
        ),
        "options": [
            "أ) 10",
            "ب) 7",
            "ج) 8",
            "د) 12",
        ],
        "answer": "ب) 7",
        "explanation": (
            "✅ الصواب: ب\n\n"
            "الضرب يتم أولاً: y * 2 = 4\n"
            "ثم الجمع: x + 4 = 3 + 4 = 7\n"
            "(أولويات العمليات: * قبل +)"
        ),
    },
    {
        "question": (
            "❓ السؤال 5\n\n"
            "int a = 5;\n\n"
            "a += 3 * 2;\n\n"
            "printf(\"%d\", a);\n\n"
            "📌 ما ناتج الكود؟"
        ),
        "options": [
            "أ) 11",
            "ب) 16",
            "ج) 10",
            "د) 8",
        ],
        "answer": "أ) 11",
        "explanation": (
            "✅ الصواب: أ\n\n"
            "3 * 2 = 6 أولاً (أولوية الضرب)\n"
            "ثم a += 6  →  5 + 6 = 11"
        ),
    },
]

# ======================================================
# 🤖 إعداد البوت
# ======================================================

if not TOKEN:
    raise RuntimeError("❌ لم يتم تعيين TELEGRAM_BOT_TOKEN في متغيرات البيئة!")

bot = telebot.TeleBot(TOKEN, parse_mode=None)

# حالة المستخدمين: كويز وأسئلة امتحان وتواصل
user_quiz_state: dict[int, int] = {}
user_quiz2_state: dict[int, int] = {}
user_exam_state: dict[int, int] = {}
user_feedback_state: set[int] = set()
broadcast_state: set[int] = set()

# ======================================================
# 👥 قاعدة بيانات المستخدمين (JSON)
# ======================================================

USERS_DB = "files/users.json"
_users_lock = threading.Lock()

# ── تأكّد من وجود مجلد files/ عند التشغيل ──────────────
os.makedirs("files", exist_ok=True)


def load_users() -> dict:
    with _users_lock:
        if not os.path.exists(USERS_DB):
            return {}
        try:
            with open(USERS_DB, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            logging.warning("users.json تالف أو غير قابل للقراءة — سيتم إعادة إنشائه")
            return {}


def save_users(users: dict):
    """كتابة آمنة: نكتب في ملف مؤقت ثم نستبدل الأصلي (atomic)"""
    with _users_lock:
        dir_ = os.path.dirname(os.path.abspath(USERS_DB))
        try:
            fd, tmp_path = tempfile.mkstemp(dir=dir_, suffix=".tmp")
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                json.dump(users, f, ensure_ascii=False, indent=2)
            os.replace(tmp_path, USERS_DB)
        except OSError as e:
            logging.error("فشل حفظ users.json: %s", e)


def register_user(user) -> bool:
    """يسجّل المستخدم ويعيد True إذا كان جديداً"""
    users = load_users()
    uid = str(user.id)
    is_new = uid not in users
    users[uid] = {
        "id": user.id,
        "name": user.first_name or "",
        "username": user.username or "",
        "joined": users.get(uid, {}).get("joined", datetime.now().strftime("%Y-%m-%d %H:%M")),
        "last_seen": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    save_users(users)
    return is_new


def get_stats() -> str:
    users = load_users()
    total = len(users)
    today = datetime.now().strftime("%Y-%m-%d")
    new_today = sum(1 for u in users.values() if u.get("joined", "").startswith(today))
    return (
        f"📊 إحصائيات البوت\n"
        f"━━━━━━━━━━━━━━━━\n"
        f"👥 إجمالي المستخدمين: {total}\n"
        f"🆕 انضموا اليوم: {new_today}\n"
        f"📅 التاريخ: {today}"
    )


def safe_send_document(chat_id: int, path: str, caption: str = ""):
    """ترسل ملف PDF مع التحقق من وجوده أولاً"""
    if not os.path.exists(path):
        bot.send_message(chat_id, f"⚠️ الملف غير متوفر حالياً، يرجى المحاولة لاحقاً.\n({path})")
        return
    with open(path, "rb") as f:
        bot.send_document(chat_id, f, caption=caption)

# ======================================================
# 🔧 لوحات المفاتيح
# ======================================================

def main_keyboard() -> ReplyKeyboardMarkup:
    kb = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    kb.add(
        KeyboardButton("📘 المنهج والأمثلة"),
        KeyboardButton("📝 أسئلة الامتحانات"),
        KeyboardButton("🧠 كويزات C"),
        KeyboardButton("💻 تحميل Code::Blocks"),
        KeyboardButton("🤖 بوتاتنا"),
        KeyboardButton("ℹ️ معلومات المصمم"),
        KeyboardButton("📬 تواصل معنا"),
    )
    return kb


def exam_nav_keyboard(index: int) -> InlineKeyboardMarkup:
    kb = InlineKeyboardMarkup(row_width=2)
    total = len(EXAM_QUESTIONS)
    buttons = []
    if index > 0:
        buttons.append(InlineKeyboardButton("⬅️ السابق", callback_data=f"exam_{index-1}"))
    if index < total - 1:
        buttons.append(InlineKeyboardButton("التالي ➡️", callback_data=f"exam_{index+1}"))
    if buttons:
        kb.add(*buttons)
    kb.add(InlineKeyboardButton(f"📋 قائمة الأسئلة", callback_data="exam_list"))
    return kb


def exam_list_keyboard(page: int = 0) -> InlineKeyboardMarkup:
    kb = InlineKeyboardMarkup(row_width=1)
    per_page = 8
    start = page * per_page
    end = min(start + per_page, len(EXAM_QUESTIONS))
    for i in range(start, end):
        q = EXAM_QUESTIONS[i]
        kb.add(InlineKeyboardButton(f"{i+1}. {q['title']}", callback_data=f"exam_{i}"))
    nav = []
    if page > 0:
        nav.append(InlineKeyboardButton("⬅️ الصفحة السابقة", callback_data=f"examlist_{page-1}"))
    if end < len(EXAM_QUESTIONS):
        nav.append(InlineKeyboardButton("الصفحة التالية ➡️", callback_data=f"examlist_{page+1}"))
    if nav:
        kb.add(*nav)
    return kb


def quiz_inline(question_index: int, options: list) -> InlineKeyboardMarkup:
    kb = InlineKeyboardMarkup(row_width=1)
    for i, opt in enumerate(options):
        kb.add(InlineKeyboardButton(opt, callback_data=f"quiz_{question_index}_{i}"))
    return kb


def quiz2_inline(question_index: int, options: list) -> InlineKeyboardMarkup:
    kb = InlineKeyboardMarkup(row_width=1)
    for i, opt in enumerate(options):
        kb.add(InlineKeyboardButton(opt, callback_data=f"q2_{question_index}_{i}"))
    return kb


def quiz_select_keyboard() -> InlineKeyboardMarkup:
    kb = InlineKeyboardMarkup(row_width=1)
    kb.add(
        InlineKeyboardButton(
            "🧠 كويز المفاهيم الأساسية",
            callback_data="quizsel_1",
        ),
        InlineKeyboardButton(
            "🔍 كويز الأخطاء والنواتج",
            callback_data="quizsel_2",
        ),
    )
    return kb


def bots_inline() -> InlineKeyboardMarkup:
    kb = InlineKeyboardMarkup(row_width=1)
    for name, link in OUR_BOTS:
        kb.add(InlineKeyboardButton(name, url=link))
    return kb


# ======================================================
# 🛠️ دوال مساعدة
# ======================================================

def _format_exam_message(index: int) -> str:
    q = EXAM_QUESTIONS[index]
    total = len(EXAM_QUESTIONS)
    lines = [
        f"📝 {q['source']}",
        f"━━━━━━━━━━━━━━━━━━━━━",
        f"السؤال {index+1} من {total}  |  {q['title']}",
        f"━━━━━━━━━━━━━━━━━━━━━",
        "",
        "❓ السؤال:",
        q["question"],
        "",
        "━━━━━━━━━━━━━━━━━━━━━",
        "✅ الحل:",
        "",
        q["solution"],
    ]
    return "\n".join(lines)


def _send_exam_question(chat_id: int, index: int, message_id: int = None):
    text = _format_exam_message(index)
    kb = exam_nav_keyboard(index)
    if message_id:
        try:
            bot.edit_message_text(
                text, chat_id, message_id,
                reply_markup=kb,
            )
        except Exception:
            bot.send_message(chat_id, text, reply_markup=kb)
    else:
        bot.send_message(chat_id, text, reply_markup=kb)


# ======================================================
# 🚀 أوامر البوت
# ======================================================

@bot.message_handler(commands=["start"])
def handle_start(message):
    user = message.from_user
    name = user.first_name or "أخي الكريم"

    is_new = register_user(user)

    # إشعار الأدمين بمستخدم جديد
    if is_new and ADMIN_ID:
        username = f"@{user.username}" if user.username else "بدون يوزرنيم"
        users = load_users()
        try:
            bot.send_message(
                ADMIN_ID,
                f"🆕 مستخدم جديد انضم للبوت!\n\n"
                f"👤 الاسم: {name}\n"
                f"📱 يوزرنيم: {username}\n"
                f"🆔 ID: {user.id}\n"
                f"📅 التاريخ: {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n"
                f"👥 إجمالي المستخدمين الآن: {len(users)}",
            )
        except Exception:
            pass

    welcome_text = (
        f"مرحباً {name}! 👋\n\n"
        "أهلاً بك في بوت شرح لغة C 🎓\n\n"
        "هنا ستجد كل ما تحتاجه لتعلّم لغة البرمجة C:\n"
        "📘 منهج كامل مع أمثلة\n"
        "📝 أسئلة امتحانات حقيقية مع الحلول\n"
        "🧠 كويزات تفاعلية\n"
        "💻 أدوات البرمجة\n\n"
        "اختر من القائمة أدناه ما تريد ⬇️"
    )
    if os.path.exists(WELCOME_IMAGE):
        with open(WELCOME_IMAGE, "rb") as img:
            bot.send_photo(message.chat.id, img, caption=welcome_text, reply_markup=main_keyboard())
    else:
        bot.send_message(message.chat.id, welcome_text, reply_markup=main_keyboard())


@bot.message_handler(commands=["stats"])
def handle_stats(message):
    if message.from_user.id != ADMIN_ID:
        return
    bot.send_message(message.chat.id, get_stats())


@bot.message_handler(commands=["broadcast"])
def handle_broadcast(message):
    if message.from_user.id != ADMIN_ID:
        return
    broadcast_state.add(message.from_user.id)
    bot.send_message(
        message.chat.id,
        "📢 أدخل الرسالة التي تريد إرسالها لجميع المستخدمين:\n"
        "(أرسل /cancel للإلغاء)",
    )


@bot.message_handler(commands=["cancel"])
def handle_cancel_cmd(message):
    broadcast_state.discard(message.from_user.id)
    user_feedback_state.discard(message.from_user.id)
    bot.send_message(message.chat.id, "تم الإلغاء ✅", reply_markup=main_keyboard())


@bot.message_handler(func=lambda m: m.from_user.id in broadcast_state)
def handle_broadcast_message(message):
    if message.from_user.id != ADMIN_ID:
        return
    if not message.text:
        bot.send_message(message.chat.id, "⚠️ أرسل رسالة نصية فقط للبث.")
        return
    broadcast_state.discard(message.from_user.id)
    users = load_users()
    success = 0
    failed = 0
    bot.send_message(message.chat.id, f"⏳ جاري الإرسال لـ {len(users)} مستخدم...")
    for uid in users:
        try:
            bot.send_message(int(uid), f"📢 رسالة من الإدارة:\n\n{message.text}")
            success += 1
            time.sleep(0.05)  # تجنب حجب تيليجرام عند الإرسال الكثيف
        except Exception:
            failed += 1
    bot.send_message(
        message.chat.id,
        f"✅ تم الإرسال!\n\n"
        f"✔️ وصلت لـ: {success} مستخدم\n"
        f"❌ فشل: {failed} مستخدم",
    )


@bot.message_handler(commands=["help"])
def handle_help(message):
    bot.send_message(
        message.chat.id,
        "المساعدة 🆘\n\n"
        "استخدم الأزرار في لوحة المفاتيح للتنقل.\n\n"
        "الأقسام المتاحة:\n"
        "📘 المنهج والأمثلة — ملفات PDF للشرح\n"
        f"📝 أسئلة الامتحانات — {len(EXAM_QUESTIONS)} سؤالاً مع الحلول\n"
        "🧠 كويزات C — اختبر معلوماتك\n"
        "💻 تحميل Code::Blocks — بيئة التطوير\n"
        "🤖 بوتاتنا — روابط بوتاتنا\n"
        "ℹ️ معلومات المصمم — من نحن\n\n"
        "للبدء من جديد: /start",
        reply_markup=main_keyboard(),
    )

# ======================================================
# 📘 قسم المنهج والأمثلة
# ======================================================

@bot.message_handler(func=lambda m: m.text == "📘 المنهج والأمثلة")
def handle_curriculum(message):
    bot.send_message(message.chat.id, "📘 جاري إرسال ملفات المنهج والأمثلة... ⏳")
    safe_send_document(message.chat.id, "files/curriculum.pdf", "📘 منهج لغة السي — أ. محمد بركه سالم موسى")
    safe_send_document(message.chat.id, "files/examples.pdf", "💡 أمثلة في لغة البرمجة C")

# ======================================================
# 📝 قسم أسئلة الامتحانات
# ======================================================

@bot.message_handler(func=lambda m: m.text == "📝 أسئلة الامتحانات")
def handle_exams(message):
    bot.send_message(message.chat.id, "📝 جاري إرسال ملفات أسئلة الامتحانات... ⏳")
    safe_send_document(message.chat.id, "files/exams1.pdf", "📚 أسئلة امتحانات كلية تقنيات الحاسوب — غوط الشعال")
    safe_send_document(message.chat.id, "files/exams2.pdf", "🏫 امتحان نصفي — مركز بيتا للتدريب")

# ======================================================
# 🧠 قسم الكويزات
# ======================================================

@bot.message_handler(func=lambda m: m.text == "🧠 كويزات C")
def handle_quiz_start(message):
    bot.send_message(
        message.chat.id,
        "🧠 اختر نوع الكويز الذي تريده 👇\n\n"
        "━━━━━━━━━━━━━━━━\n"
        "🧠 كويز المفاهيم الأساسية\n"
        f"   {len(QUIZZES)} سؤال في المفاهيم والبنية\n\n"
        "🔍 كويز الأخطاء والنواتج\n"
        f"   {len(QUIZ2_QUESTIONS)} سؤال — اكتشف الخطأ أو ناتج الكود\n"
        "━━━━━━━━━━━━━━━━",
        reply_markup=quiz_select_keyboard(),
    )


@bot.callback_query_handler(func=lambda c: c.data.startswith("quizsel_"))
def handle_quiz_select(call):
    bot.answer_callback_query(call.id)
    bot.edit_message_reply_markup(call.message.chat.id, call.message.message_id, reply_markup=None)
    choice = call.data.split("_")[1]
    if choice == "1":
        user_quiz_state[call.from_user.id] = 0
        _send_quiz_question(call.message.chat.id, call.from_user.id, 0)
    else:
        user_quiz2_state[call.from_user.id] = 0
        _send_quiz2_question(call.message.chat.id, call.from_user.id, 0)


# ── الكويز 1: المفاهيم ─────────────────────────────────

def _send_quiz_question(chat_id: int, user_id: int, index: int):
    if index >= len(QUIZZES):
        bot.send_message(
            chat_id,
            "🎉 أنهيت كويز المفاهيم!\n\nأحسنت، واصل تعلّمك وعد لاحقاً لأسئلة جديدة! 💪",
            reply_markup=main_keyboard(),
        )
        user_quiz_state.pop(user_id, None)
        return
    q = QUIZZES[index]
    num = index + 1
    total = len(QUIZZES)
    bot.send_message(
        chat_id,
        f"🧠 كويز المفاهيم — سؤال {num}/{total}\n"
        f"━━━━━━━━━━━━━━━━\n\n"
        f"{q['question']}",
        reply_markup=quiz_inline(index, q["options"]),
    )


@bot.callback_query_handler(func=lambda c: c.data.startswith("quiz_"))
def handle_quiz_answer(call):
    parts = call.data.split("_")
    q_index = int(parts[1])
    chosen = int(parts[2])
    user_id = call.from_user.id
    q = QUIZZES[q_index]
    correct = q["answer"]
    if chosen == correct:
        result_text = f"✅ إجابة صحيحة!\n\n{q['explanation']}"
    else:
        result_text = (
            f"❌ إجابة خاطئة.\n\n"
            f"اخترتَ: {q['options'][chosen]}\n"
            f"الصواب: {q['options'][correct]}\n\n"
            f"{q['explanation']}"
        )
    bot.answer_callback_query(call.id)
    bot.edit_message_reply_markup(call.message.chat.id, call.message.message_id, reply_markup=None)
    bot.send_message(call.message.chat.id, result_text)
    next_index = q_index + 1
    user_quiz_state[user_id] = next_index
    _send_quiz_question(call.message.chat.id, user_id, next_index)


# ── الكويز 2: الأخطاء والنواتج ────────────────────────

def _send_quiz2_question(chat_id: int, user_id: int, index: int):
    if index >= len(QUIZ2_QUESTIONS):
        bot.send_message(
            chat_id,
            "🎉 أنهيت كويز الأخطاء والنواتج!\n\nممتاز، استمر في التطبيق والتدريب! 💪",
            reply_markup=main_keyboard(),
        )
        user_quiz2_state.pop(user_id, None)
        return
    q = QUIZ2_QUESTIONS[index]
    num = index + 1
    total = len(QUIZ2_QUESTIONS)
    bot.send_message(
        chat_id,
        f"🔍 كويز الأخطاء والنواتج — سؤال {num}/{total}\n"
        f"━━━━━━━━━━━━━━━━\n\n"
        f"{q['question']}",
        reply_markup=quiz2_inline(index, q["options"]),
    )


@bot.callback_query_handler(func=lambda c: c.data.startswith("q2_"))
def handle_quiz2_answer(call):
    parts = call.data.split("_")
    q_index = int(parts[1])
    chosen = int(parts[2])
    user_id = call.from_user.id
    q = QUIZ2_QUESTIONS[q_index]
    chosen_text = q["options"][chosen]
    correct_text = q["answer"]
    if chosen_text == correct_text:
        result_text = f"✅ إجابة صحيحة!\n\n{q['explanation']}"
    else:
        result_text = (
            f"❌ إجابة خاطئة.\n\n"
            f"اخترتَ: {chosen_text}\n"
            f"الصواب: {correct_text}\n\n"
            f"{q['explanation']}"
        )
    bot.answer_callback_query(call.id)
    bot.edit_message_reply_markup(call.message.chat.id, call.message.message_id, reply_markup=None)
    bot.send_message(call.message.chat.id, result_text)
    next_index = q_index + 1
    user_quiz2_state[user_id] = next_index
    _send_quiz2_question(call.message.chat.id, user_id, next_index)

# ======================================================
# 💻 قسم تحميل Code::Blocks
# ======================================================

@bot.message_handler(func=lambda m: m.text == "💻 تحميل Code::Blocks")
def handle_codeblocks(message):
    kb = InlineKeyboardMarkup()
    kb.add(InlineKeyboardButton("⬇️ تحميل Code::Blocks (الموقع الرسمي)", url=CODEBLOCKS_LINK))
    bot.send_message(
        message.chat.id,
        "💻 تحميل Code::Blocks\n\n"
        "Code::Blocks هو بيئة تطوير مجانية ومفتوحة المصدر لكتابة وتشغيل برامج C و C++.\n\n"
        "خطوات التثبيت:\n"
        "1️⃣ اضغط الزر أدناه لفتح الموقع الرسمي\n"
        "2️⃣ اختر الإصدار المناسب لنظامك (Windows/Mac/Linux)\n"
        "3️⃣ نُوصي بتحميل النسخة التي تحتوي على MinGW (للـ Windows)\n"
        "4️⃣ ثبّت البرنامج وابدأ البرمجة! 🚀\n\n"
        "نصيحة: اختر النسخة codeblocks-XX.XXmingw-setup.exe لأنها تحتوي على المُترجم.",
        reply_markup=kb,
    )

# ======================================================
# 🤖 قسم بوتاتنا
# ======================================================

@bot.message_handler(func=lambda m: m.text == "🤖 بوتاتنا")
def handle_our_bots(message):
    bot.send_message(
        message.chat.id,
        "🤖 البوتات الخاصة بنا\n\n"
        "اضغط على أي بوت للانتقال إليه مباشرةً 👇\n\n"
        "⏳ انتظروا بقية المواد ...\n\n"
        "——————————————\n"
        f"{ORG_NAME}",
        reply_markup=bots_inline(),
    )

# ======================================================
# 📬 قسم التواصل معنا
# ======================================================

def cancel_keyboard() -> ReplyKeyboardMarkup:
    kb = ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(KeyboardButton("❌ إلغاء"))
    return kb


@bot.message_handler(func=lambda m: m.text == "📬 تواصل معنا")
def handle_feedback_start(message):
    user_feedback_state.add(message.from_user.id)
    bot.send_message(
        message.chat.id,
        "📬 تواصل معنا\n\n"
        "اكتب سؤالك أو اقتراحك وسيصلنا مباشرةً 👇\n\n"
        "اضغط ❌ إلغاء للرجوع.",
        reply_markup=cancel_keyboard(),
    )


@bot.message_handler(func=lambda m: m.text == "❌ إلغاء")
def handle_cancel(message):
    user_feedback_state.discard(message.from_user.id)
    bot.send_message(message.chat.id, "تم الإلغاء ✅", reply_markup=main_keyboard())


@bot.message_handler(func=lambda m: m.from_user.id in user_feedback_state)
def handle_feedback_message(message):
    if not message.text:
        bot.send_message(
            message.chat.id,
            "⚠️ يرجى إرسال رسالة نصية فقط.\nاكتب سؤالك أو اقتراحك 👇",
        )
        return
    user = message.from_user
    name = user.first_name or ""
    username = f"@{user.username}" if user.username else "بدون يوزرنيم"

    if ADMIN_ID:
        try:
            bot.send_message(
                ADMIN_ID,
                f"📬 رسالة جديدة من البوت\n\n"
                f"👤 الاسم: {name}\n"
                f"📱 يوزرنيم: {username}\n"
                f"🆔 ID: {user.id}\n\n"
                f"💬 الرسالة:\n{message.text}",
            )
        except Exception as e:
            logging.warning("فشل إرسال رسالة للأدمين: %s", e)

    user_feedback_state.discard(user.id)
    bot.send_message(
        message.chat.id,
        "✅ تم إرسال رسالتك بنجاح!\nسنرد عليك في أقرب وقت 🙏",
        reply_markup=main_keyboard(),
    )


# ======================================================
# ℹ️ قسم معلومات المصمم
# ======================================================

@bot.message_handler(func=lambda m: m.text == "ℹ️ معلومات المصمم")
def handle_designer_info(message):
    kb = InlineKeyboardMarkup()
    kb.add(InlineKeyboardButton("📢 زيارة القناة", url=DESIGNER_CHANNEL))
    bot.send_message(
        message.chat.id,
        f"ℹ️ معلومات المصمم\n\n"
        f"👤 الاسم: {DESIGNER_NAME}\n"
        f"📱 يوزرنيم: {DESIGNER_USERNAME}\n\n"
        f"📝 نبذة:\n{DESIGNER_BIO}\n\n"
        f"🔗 تواصل معي عبر القناة الرسمية:",
        reply_markup=kb,
    )

# ======================================================
# 🔄 رسالة افتراضية
# ======================================================

@bot.message_handler(func=lambda m: m.text is not None)
def handle_unknown(message):
    bot.send_message(
        message.chat.id,
        "⚠️ لم أفهم ما كتبتَه.\n"
        "استخدم الأزرار في لوحة المفاتيح أو اكتب /start للبدء.",
        reply_markup=main_keyboard(),
    )

# ======================================================
# ▶️ تشغيل البوت
# ======================================================

def _start_bot():
    """يحذف أي webhook معلّق ثم يبدأ الـ polling مع إعادة محاولة تلقائية"""
    # حذف الـ webhook أولاً لضمان عدم التعارض
    for attempt in range(5):
        try:
            bot.remove_webhook()
            break
        except Exception:
            time.sleep(2)

    print("✅ البوت يعمل... اضغط Ctrl+C للإيقاف")

    while True:
        try:
            bot.infinity_polling(
                timeout=60,
                long_polling_timeout=30,
                allowed_updates=["message", "callback_query"],
                skip_pending=True,       # تجاهل الرسائل التي وصلت أثناء التوقف
                restart_on_change=False,
            )
        except KeyboardInterrupt:
            print("⛔ تم إيقاف البوت.")
            break
        except Exception as e:
            err = str(e)
            if "409" in err:
                # نسخة أخرى لا تزال تعمل — ننتظر حتى تنتهي
                logging.warning("409: نسخة أخرى نشطة — إعادة المحاولة بعد 30 ثانية")
                time.sleep(30)
            else:
                logging.error("خطأ في polling: %s — إعادة المحاولة بعد 10 ثوانٍ", e)
                time.sleep(10)


if __name__ == "__main__":
    _start_bot()
