"""Streamlit host for Satyajeet Yadav's portfolio website.

portfolio.html is the full page. This app inlines the photos, shows the page
full width, and adds a small bridge so the menu, links and photo viewer work
inside Streamlit.
Run locally:  pip install -r requirements.txt  then  streamlit run app.py
"""
import base64
import re
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

HERE = Path(__file__).parent

st.set_page_config(page_title="Satyajeet Yadav | Data Analyst", page_icon="📊", layout="wide",
                   initial_sidebar_state="collapsed")

st.markdown(
    """<style>
    header, [data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"],
    [data-testid="stStatusWidget"], footer, #MainMenu {display:none !important}
    .block-container {padding:0 !important; max-width:100% !important}
    [data-testid="stAppViewContainer"] {background:#04060B}
    iframe {display:block; border:0}
    </style>""",
    unsafe_allow_html=True,
)

# Runs inside the page frame: resizes the frame to the page height, keeps the floating
# menu on screen, makes #links scroll the Streamlit page, and places the photo viewer.
BRIDGE = """
<style>
nav{position:relative!important;top:0!important;z-index:20}
body::before{display:none!important}
html,body{overflow:hidden}
</style>
<script>
(function(){
  var fr=window.frameElement, P=window.parent, PD=P.document;
  if(!fr){return}
  function sc(){return PD.querySelector('[data-testid="stMain"]')||PD.querySelector('section.main')||PD.scrollingElement}
  function resize(){fr.style.height=document.body.offsetHeight+'px'}
  try{new ResizeObserver(resize).observe(document.body)}catch(e){}
  window.addEventListener('load',resize);resize();
  var nav=document.querySelector('nav'),lb=document.getElementById('lb');
  function place(){
    var r=fr.getBoundingClientRect();
    var max=document.body.offsetHeight-nav.offsetHeight-40;
    nav.style.transform='translateY('+Math.min(Math.max(0,-r.top),max)+'px)';
    if(lb&&!lb.hidden){lb.style.inset='auto';lb.style.left='0';lb.style.width='100%';
      lb.style.position='absolute';lb.style.top=Math.max(0,-r.top)+'px';lb.style.height=P.innerHeight+'px'}
  }
  var c=sc();(c===PD.scrollingElement?P:c).addEventListener('scroll',place,{passive:true});
  P.addEventListener('resize',place);place();
  if(lb){new MutationObserver(place).observe(lb,{attributes:true,attributeFilter:['hidden']})}
  document.addEventListener('click',function(e){
    var a=e.target.closest('a[href^="#"]');if(!a){return}
    e.preventDefault();
    var id=a.getAttribute('href').slice(1),t=id==='top'?document.body:document.getElementById(id);
    if(!t){return}
    var cc=sc(),f=fr.getBoundingClientRect();
    var cTop=cc===PD.scrollingElement?0:cc.getBoundingClientRect().top;
    var y=(f.top-cTop)+cc.scrollTop+t.getBoundingClientRect().top-(id==='top'?0:90);
    cc.scrollTo({top:Math.max(0,y),behavior:'smooth'});
  });
})();
</script>
"""


@st.cache_data
def build_page() -> str:
    html = (HERE / "portfolio.html").read_text(encoding="utf-8")

    def inline(match):
        name = match.group(2)
        data = base64.b64encode((HERE / name).read_bytes()).decode()
        return f'{match.group(1)}="data:image/jpeg;base64,{data}"'

    html = re.sub(r'(src|data-src)="(img/[^"]+\.jpg)"', inline, html)
    html = html.replace(' loading="lazy"', "")
    return (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        "<style>body{margin:0}[hidden]{display:none!important}img{max-width:100%}</style>"
        "</head><body>" + html + BRIDGE + "</body></html>"
    )


components.html(build_page(), height=1400, scrolling=False)
