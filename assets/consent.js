/* Cookie consent and Google Analytics for bestliapp.github.io.
 * Google Analytics is only loaded after the visitor allows it in the banner. The choice is kept in
 * localStorage ("bestli-consent": "granted" | "denied") and can be changed from any element with a
 * data-cookie-settings attribute (the footer link this script adds, and the Privacy Policy). */
(function () {
  var GA_ID = "G-3MCDVWN61G";
  var KEY = "bestli-consent";
  var T = {
    en: ["We'd like to use Google Analytics cookies to see how visitors use this website. They're only set if you allow them.", "Allow", "Decline", "Cookie settings", "Privacy Policy"],
    bg: ["Бихме искали да използваме бисквитки на Google Analytics, за да виждаме как посетителите използват този уебсайт. Те се задават само ако ги разрешите.", "Разреши", "Откажи", "Настройки за бисквитки", "Политика за поверителност"],
    cs: ["Rádi bychom používali soubory cookie Google Analytics, abychom viděli, jak návštěvníci tento web používají. Nastaví se jen tehdy, když je povolíte.", "Povolit", "Odmítnout", "Nastavení cookies", "Zásady ochrany osobních údajů"],
    da: ["Vi vil gerne bruge cookies fra Google Analytics til at se, hvordan besøgende bruger dette websted. De sættes kun, hvis du tillader dem.", "Tillad", "Afvis", "Cookieindstillinger", "Privatlivspolitik"],
    de: ["Wir möchten Cookies von Google Analytics verwenden, um zu sehen, wie Besucher diese Website nutzen. Sie werden nur gesetzt, wenn du sie erlaubst.", "Erlauben", "Ablehnen", "Cookie-Einstellungen", "Datenschutzerklärung"],
    el: ["Θα θέλαμε να χρησιμοποιούμε cookies του Google Analytics για να βλέπουμε πώς χρησιμοποιούν οι επισκέπτες αυτόν τον ιστότοπο. Ορίζονται μόνο αν τα επιτρέψετε.", "Αποδοχή", "Απόρριψη", "Ρυθμίσεις cookies", "Πολιτική απορρήτου"],
    es: ["Nos gustaría usar cookies de Google Analytics para ver cómo usan los visitantes este sitio web. Solo se instalan si las permites.", "Permitir", "Rechazar", "Ajustes de cookies", "Política de privacidad"],
    et: ["Soovime kasutada Google Analyticsi küpsiseid, et näha, kuidas külastajad seda veebisaiti kasutavad. Need salvestatakse ainult siis, kui sa need lubad.", "Luba", "Keeldu", "Küpsiste seaded", "Privaatsuspoliitika"],
    fi: ["Haluaisimme käyttää Google Analyticsin evästeitä nähdäksemme, miten kävijät käyttävät tätä sivustoa. Ne asetetaan vain, jos sallit ne.", "Salli", "Hylkää", "Evästeasetukset", "Tietosuojakäytäntö"],
    fr: ["Nous aimerions utiliser les cookies de Google Analytics pour voir comment les visiteurs utilisent ce site. Ils ne sont déposés que si vous les autorisez.", "Autoriser", "Refuser", "Paramètres des cookies", "Politique de confidentialité"],
    hi: ["हम यह देखने के लिए Google Analytics कुकीज़ का उपयोग करना चाहेंगे कि विज़िटर इस वेबसाइट का उपयोग कैसे करते हैं। ये केवल तभी सेट होती हैं जब आप अनुमति देते हैं।", "अनुमति दें", "अस्वीकार करें", "कुकी सेटिंग्स", "गोपनीयता नीति"],
    hr: ["Željeli bismo koristiti kolačiće Google Analyticsa kako bismo vidjeli kako posjetitelji koriste ovu web-stranicu. Postavljaju se samo ako ih dopustite.", "Dopusti", "Odbij", "Postavke kolačića", "Pravila o privatnosti"],
    hu: ["Szeretnénk Google Analytics-sütiket használni, hogy lássuk, hogyan használják a látogatók ezt a weboldalt. Csak akkor állítjuk be őket, ha engedélyezed.", "Engedélyezem", "Elutasítom", "Süti-beállítások", "Adatvédelmi tájékoztató"],
    it: ["Vorremmo usare i cookie di Google Analytics per vedere come i visitatori usano questo sito. Vengono impostati solo se li consenti.", "Consenti", "Rifiuta", "Impostazioni cookie", "Informativa sulla privacy"],
    ja: ["訪問者がこのウェブサイトをどのように利用しているかを把握するため、GoogleアナリティクスのCookieを使用したいと考えています。Cookieは許可した場合にのみ設定されます。", "許可する", "拒否する", "Cookie設定", "プライバシーポリシー"],
    ko: ["방문자가 이 웹사이트를 어떻게 이용하는지 알아보기 위해 Google 애널리틱스 쿠키를 사용하고자 합니다. 허용하는 경우에만 설정됩니다.", "허용", "거부", "쿠키 설정", "개인정보 처리방침"],
    lt: ["Norėtume naudoti „Google Analytics“ slapukus, kad matytume, kaip lankytojai naudojasi šia svetaine. Jie nustatomi tik jums leidus.", "Leisti", "Atmesti", "Slapukų nustatymai", "Privatumo politika"],
    lv: ["Vēlamies izmantot Google Analytics sīkdatnes, lai redzētu, kā apmeklētāji izmanto šo vietni. Tās tiek iestatītas tikai tad, ja jūs tās atļaujat.", "Atļaut", "Noraidīt", "Sīkdatņu iestatījumi", "Privātuma politika"],
    nl: ["We willen graag cookies van Google Analytics gebruiken om te zien hoe bezoekers deze website gebruiken. Ze worden alleen geplaatst als je ze toestaat.", "Toestaan", "Weigeren", "Cookie-instellingen", "Privacybeleid"],
    no: ["Vi vil gjerne bruke informasjonskapsler fra Google Analytics for å se hvordan besøkende bruker dette nettstedet. De settes bare hvis du tillater dem.", "Tillat", "Avslå", "Innstillinger for informasjonskapsler", "Personvernerklæring"],
    pl: ["Chcielibyśmy używać plików cookie Google Analytics, aby sprawdzać, jak odwiedzający korzystają z tej strony. Są zapisywane tylko wtedy, gdy na to pozwolisz.", "Zezwól", "Odrzuć", "Ustawienia cookies", "Polityka prywatności"],
    pt: ["Gostaríamos de usar cookies do Google Analytics para ver como os visitantes usam este site. Só são definidos se os permitir.", "Permitir", "Recusar", "Definições de cookies", "Política de Privacidade"],
    ro: ["Am dori să folosim cookie-uri Google Analytics pentru a vedea cum folosesc vizitatorii acest site. Sunt setate doar dacă le permiți.", "Permite", "Refuză", "Setări cookie", "Politica de confidențialitate"],
    ru: ["Мы хотели бы использовать файлы cookie Google Analytics, чтобы видеть, как посетители пользуются этим сайтом. Они устанавливаются, только если вы это разрешите.", "Разрешить", "Отклонить", "Настройки cookie", "Политика конфиденциальности"],
    sk: ["Radi by sme používali súbory cookie Google Analytics, aby sme videli, ako návštevníci používajú tento web. Nastavia sa len vtedy, keď ich povolíte.", "Povoliť", "Odmietnuť", "Nastavenia cookies", "Zásady ochrany osobných údajov"],
    sl: ["Radi bi uporabljali piškotke Google Analytics, da bi videli, kako obiskovalci uporabljajo to spletno mesto. Nastavijo se le, če jih dovolite.", "Dovoli", "Zavrni", "Nastavitve piškotkov", "Politika zasebnosti"],
    sr: ["Желели бисмо да користимо колачиће Google Analytics-а да бисмо видели како посетиоци користе овај веб-сајт. Постављају се само ако их дозволите.", "Дозволи", "Одбиј", "Подешавања колачића", "Политика приватности"],
    "sr-Latn": ["Želeli bismo da koristimo kolačiće Google Analytics-a da bismo videli kako posetioci koriste ovaj veb-sajt. Postavljaju se samo ako ih dozvolite.", "Dozvoli", "Odbij", "Podešavanja kolačića", "Politika privatnosti"],
    sv: ["Vi vill gärna använda cookies från Google Analytics för att se hur besökare använder den här webbplatsen. De sätts bara om du tillåter dem.", "Tillåt", "Avböj", "Cookieinställningar", "Integritetspolicy"],
    th: ["เราต้องการใช้คุกกี้ของ Google Analytics เพื่อดูว่าผู้เยี่ยมชมใช้เว็บไซต์นี้อย่างไร คุกกี้จะถูกตั้งค่าก็ต่อเมื่อคุณอนุญาตเท่านั้น", "อนุญาต", "ปฏิเสธ", "การตั้งค่าคุกกี้", "นโยบายความเป็นส่วนตัว"],
    tr: ["Ziyaretçilerin bu web sitesini nasıl kullandığını görmek için Google Analytics çerezlerini kullanmak istiyoruz. Bu çerezler yalnızca izin verirseniz yerleştirilir.", "İzin ver", "Reddet", "Çerez ayarları", "Gizlilik Politikası"],
    uk: ["Ми хотіли б використовувати файли cookie Google Analytics, щоб бачити, як відвідувачі користуються цим вебсайтом. Вони встановлюються, лише якщо ви це дозволите.", "Дозволити", "Відхилити", "Налаштування cookie", "Політика конфіденційності"],
    "zh-Hans": ["我们希望使用 Google Analytics Cookie 来了解访客如何使用本网站。只有在您允许后才会设置这些 Cookie。", "允许", "拒绝", "Cookie 设置", "隐私政策"]
  };
  var PRIVACY_LANGS = ["bg","cs","da","de","el","es","et","fi","fr","hi","hr","hu","it","ja","ko","lt","lv","nl","no","pl","pt","ro","ru","sk","sl","sr","sv","th","tr","uk","zh-Hans"];

  var lang = (document.documentElement.getAttribute("lang") || "en");
  var t = T[lang] || T[lang.split("-")[0]] || T.en;
  var privacyLang = lang === "sr-Latn" ? "sr" : lang;
  var privacyUrl = PRIVACY_LANGS.indexOf(privacyLang) >= 0 ? "/privacy/" + privacyLang + "/" : "/privacy/";

  function read() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  function write(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }

  var loaded = false;
  function loadAnalytics() {
    if (loaded) return;
    loaded = true;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag("js", new Date());
    window.gtag("config", GA_ID, { allow_google_signals: false, allow_ad_personalization_signals: false });
    var s = document.createElement("script");
    s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=" + GA_ID;
    document.head.appendChild(s);
  }

  function clearAnalyticsCookies() {
    var host = location.hostname, parts = host.split("."), domains = ["", host, "." + host];
    if (parts.length > 2) domains.push("." + parts.slice(-2).join("."));
    document.cookie.split(";").forEach(function (c) {
      var name = c.split("=")[0].trim();
      if (name === "_ga" || name.indexOf("_ga_") === 0) {
        domains.forEach(function (d) {
          document.cookie = name + "=; Max-Age=0; path=/" + (d ? "; domain=" + d : "");
        });
      }
    });
  }

  var css = ".bc-banner{position:fixed;left:16px;right:16px;bottom:16px;z-index:9999;max-width:560px;margin:0 auto;background:#fffdf9;color:#19130e;border:1px solid #eadfcd;border-radius:22px;box-shadow:0 18px 48px rgba(98,61,16,.18);padding:18px 20px;font:15px/1.5 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif}" +
    ".bc-banner p{margin:0 0 14px}.bc-banner a{color:#c26100;font-weight:700}" +
    ".bc-actions{display:flex;gap:10px;flex-wrap:wrap}" +
    ".bc-actions button{flex:1 1 140px;border:0;border-radius:999px;padding:11px 18px;font:700 15px system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;cursor:pointer}" +
    ".bc-allow{background:linear-gradient(135deg,#f47b00,#ff9a18);color:#fff}.bc-decline{background:#fff0d5;color:#19130e}" +
    ".bc-link{background:none;border:0;padding:0;font:inherit;color:inherit;text-decoration:underline;cursor:pointer}";
  var style = document.createElement("style");
  style.textContent = css;
  document.head.appendChild(style);

  var banner = null;
  function hideBanner() { if (banner) { banner.remove(); banner = null; } }
  function showBanner() {
    if (banner) return;
    banner = document.createElement("div");
    banner.className = "bc-banner";
    banner.setAttribute("role", "dialog");
    banner.setAttribute("aria-label", t[3]);
    var p = document.createElement("p");
    p.textContent = t[0] + " ";
    var a = document.createElement("a");
    a.href = privacyUrl;
    a.textContent = t[4];
    p.appendChild(a);
    var actions = document.createElement("div");
    actions.className = "bc-actions";
    var decline = document.createElement("button");
    decline.className = "bc-decline";
    decline.type = "button";
    decline.textContent = t[2];
    var allow = document.createElement("button");
    allow.className = "bc-allow";
    allow.type = "button";
    allow.textContent = t[1];
    actions.appendChild(decline);
    actions.appendChild(allow);
    banner.appendChild(p);
    banner.appendChild(actions);
    allow.addEventListener("click", function () { write("granted"); hideBanner(); loadAnalytics(); });
    decline.addEventListener("click", function () {
      var wasOn = read() === "granted";
      write("denied");
      hideBanner();
      if (wasOn) { clearAnalyticsCookies(); location.reload(); }
    });
    document.body.appendChild(banner);
  }

  function start() {
    // "Cookie settings" in the footer of every page that has one.
    var foot = document.querySelector("footer .foot > div:last-child") || document.querySelector("footer");
    if (foot && !document.querySelector("[data-cookie-settings]")) {
      var b = document.createElement("button");
      b.type = "button";
      b.className = "bc-link";
      b.setAttribute("data-cookie-settings", "");
      b.textContent = t[3];
      foot.appendChild(b);
    }
    document.addEventListener("click", function (e) {
      var el = e.target.closest && e.target.closest("[data-cookie-settings]");
      if (el) { e.preventDefault(); showBanner(); }
    });
    var choice = read();
    if (choice === "granted") loadAnalytics();
    else if (choice !== "denied") showBanner();
  }

  // Remember a language picked from a language menu, so the English pages stop sending the
  // visitor to their system language (see the lang-redirect script in the English pages).
  var CODES = ["en", "hu", "de", "fr", "it", "es", "nl", "pt", "da", "sv", "no", "nb", "fi", "pl", "cs", "sk", "sl", "hr", "sr", "sr-Latn",
    "bg", "ro", "el", "et", "lv", "lt", "ru", "uk", "tr", "hi", "th", "ja", "ko", "zh-Hans"];
  document.addEventListener("change", function (e) {
    var s = e.target;
    if (!s || s.tagName !== "SELECT" || !(s.hasAttribute("data-lang-menu") || /location\.href/.test(s.getAttribute("onchange") || ""))) return;
    var m = String(s.value).match(/\/([A-Za-z-]+)\/$/), c = m && CODES.indexOf(m[1]) >= 0 ? m[1] : "en";
    try { localStorage.setItem("bestli-lang", c === "nb" ? "no" : c); } catch (err) {}
  }, true);


  /* store_click: which store button was used, and where on the page. Sent only when Analytics was
   * allowed (window.gtag exists only after consent). Store links open in a new page, so the event
   * uses the beacon transport. */
  document.addEventListener("click", function (e) {
    var a = e.target && e.target.closest ? e.target.closest("a[href]") : null;
    if (!a || !loaded || !window.gtag) return;
    var h = a.getAttribute("href") || "", store = /apps\.apple\.com/.test(h) ? "app_store" : /play\.google\.com/.test(h) ? "google_play" : "";
    if (!store) return;
    var sec = a.closest("section[id], header, footer, nav"), place = sec ? (sec.id || sec.tagName.toLowerCase()) : "page";
    if (a.closest(".hero")) place = "hero";
    var page = location.pathname.indexOf("/for/") >= 0 ? "profession" : location.pathname.indexOf("/guide") >= 0 ? "guide" : "home";
    window.gtag("event", "store_click", { store: store, place: place, page_type: page, transport_type: "beacon" });
  }, true);

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start);
  else start();
})();
