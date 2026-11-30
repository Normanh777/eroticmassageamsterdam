(function(){var on=0;function start(){if(on)return;on=1;!function(Gleap,t,i){if(!(Gleap=window.Gleap=window.Gleap||[]).invoked){for(window.GleapActions=[],Gleap.invoked=!0,Gleap.methods=["identify","setEnvironment","setTags","attachCustomData","setCustomData","removeCustomData","clearCustomData","registerCustomAction","trackEvent","log","preFillForm","showSurvey","sendSilentCrashReport","startFeedbackFlow","startBot","setAppBuildNumber","setAppVersionCode","setApiUrl","setFrameUrl","isOpened","open","close","on","setLanguage","setOfflineMode","initialize","disableConsoleLogOverwrite","logEvent","hide","enableShortcuts","showFeedbackButton","destroy","getIdentity","isUserIdentified","clearIdentity","openConversations","openConversation","openHelpCenterCollection","openHelpCenterArticle","openHelpCenter","searchHelpCenter","openNewsArticle","openChecklists","startChecklist","openNews","openFeatureRequests","isLiveMode"],Gleap.f=function(e){return function(){var t=Array.prototype.slice.call(arguments);window.GleapActions.push({e:e,a:t})}},t=0;t<Gleap.methods.length;t++)Gleap[i=Gleap.methods[t]]=Gleap.f(i);Gleap.load=function(){var t=document.getElementsByTagName("head")[0],i=document.createElement("script");i.type="text/javascript",i.async=!0,i.src="https://sdk.gleap.io/latest/index.js",t.appendChild(i)},Gleap.load(),Gleap.initialize("__GLEAP_KEY__")}}()}
function later(){setTimeout(start,12000)}
if(document.readyState==="complete")later();else window.addEventListener("load",later,{once:true});
["pointerdown","keydown"].forEach(function(ev){window.addEventListener(ev,start,{once:true,passive:true})});
document.addEventListener("click",function(e){var b=e.target.closest&&e.target.closest("[data-chat]");if(!b)return;e.preventDefault();start();window.Gleap.open()});
})();
(function(){function root(e){return e.closest&&e.closest("[data-pv-root]")}
function go(r,i){var m=r.querySelector(".pv-main"),n=m.children.length;i=(i+n)%n;m.scrollTo({left:i*m.clientWidth,behavior:"smooth"})}
function cur(m){return Math.round(m.scrollLeft/m.clientWidth)}
document.addEventListener("click",function(e){var b=e.target.closest&&e.target.closest("[data-pv],[data-pv-step]");if(!b)return;var r=root(b);if(!r)return;var m=r.querySelector(".pv-main");if(b.hasAttribute("data-pv"))go(r,+b.getAttribute("data-pv"));else go(r,cur(m)+(+b.getAttribute("data-pv-step")))});
[].forEach.call(document.querySelectorAll("[data-pv-root]"),function(r){var m=r.querySelector(".pv-main"),t=r.querySelectorAll("[data-pv]"),k;m.addEventListener("scroll",function(){clearTimeout(k);k=setTimeout(function(){var c=cur(m);[].forEach.call(t,function(b,i){b.classList.toggle("on",i===c)});if(t[c])t[c].scrollIntoView({block:"nearest",inline:"nearest"})},80)},{passive:true});
m.addEventListener("keydown",function(e){if(e.key==="ArrowRight")go(r,cur(m)+1);if(e.key==="ArrowLeft")go(r,cur(m)-1)})})})();

(function(){var K="ema-consent",ID="GTM-KQKSRH7Q",nl=(document.documentElement.lang||"").indexOf("nl")===0,done=0;
function get(){try{return localStorage.getItem(K)}catch(e){return null}}
function set(v){try{localStorage.setItem(K,v)}catch(e){}}
function gtm(){if(done)return;done=1;var w=window;w.dataLayer=w.dataLayer||[];function g(){w.dataLayer.push(arguments)}
g("consent","default",{analytics_storage:"granted",ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied"});
w.dataLayer.push({"gtm.start":new Date().getTime(),event:"gtm.js"});var s=document.createElement("script");s.async=true;s.src="https://www.googletagmanager.com/gtm.js?id="+ID;document.head.appendChild(s)}
function bar(){if(document.getElementById("ck"))return;var d=document.createElement("div");d.id="ck";d.className="ck";d.setAttribute("role","dialog");d.setAttribute("aria-label",nl?"Cookies":"Cookies");
d.innerHTML='<p>'+(nl?'Wij gebruiken analytische cookies om te zien hoe de website wordt gebruikt. Mogen wij deze plaatsen? ':'We use analytics cookies to see how the website is used. May we place them? ')+'<a href="'+(nl?"/nl/privacy/":"/privacy/")+'">'+(nl?"Meer informatie":"More information")+'</a></p><div><button type="button" class="btn btn-sm btn-ghost" data-ck="no">'+(nl?"Weigeren":"Decline")+'</button><button type="button" class="btn btn-sm" data-ck="yes">'+(nl?"Accepteren":"Accept")+'</button></div>';
document.body.appendChild(d)}
document.addEventListener("click",function(e){var t=e.target.closest&&e.target.closest("[data-ck],[data-cookies]");if(!t)return;
if(t.hasAttribute("data-cookies")){e.preventDefault();bar();return}
var v=t.getAttribute("data-ck"),was=get();set(v);var k=document.getElementById("ck");if(k)k.remove();if(v==="yes")gtm();else if(was==="yes")location.reload()});
var c=get();if(c==="yes")gtm();else if(c!=="no"){if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",bar);else bar()}
})();
