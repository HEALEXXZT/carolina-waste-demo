"use strict";

const menu = document.querySelector(".menu");
const panel = document.querySelector("#mobile-menu");
const toggles = [menu, document.querySelector(".dock-menu")];
let opener = menu;
function setMenu(open) {
  panel.hidden = !open;
  toggles.forEach(toggle => toggle.setAttribute("aria-expanded", String(open)));
  menu.setAttribute("aria-label", open ? "Close site menu" : "Open site menu");
  if (open) panel.querySelector("a").focus({preventScroll:true});
}
toggles.forEach(toggle => toggle.addEventListener("click", () => {
  opener = toggle;
  setMenu(panel.hidden);
}));
const groups = [...document.querySelectorAll(".nav-group")];
groups.forEach(group => group.addEventListener("toggle", () => {
  if (group.open) groups.filter(other => other !== group && other.open).forEach(other => other.open = false);
}));
document.addEventListener("click", event => {
  groups.filter(group => !group.contains(event.target)).forEach(group => group.open = false);
  if (!panel.hidden && !panel.contains(event.target) && !toggles.some(toggle => toggle.contains(event.target))) setMenu(false);
});
document.addEventListener("keydown", event => {
  if (event.key !== "Escape") return;
  const openGroup = groups.find(group => group.open);
  if (openGroup) {
    openGroup.open = false;
    openGroup.querySelector("summary").focus();
  } else if (!panel.hidden) {
    setMenu(false);
    opener.focus();
  }
});
matchMedia("(min-width:1051px)").addEventListener("change", event => {
  if (event.matches) setMenu(false);
});
const loading = document.querySelector(".load-line");
function finishLoading() { loading.classList.remove("busy"); }
if (document.readyState !== "complete") {
  loading.classList.add("busy");
  window.addEventListener("load", finishLoading, {once:true});
}
window.addEventListener("pageshow", finishLoading);
document.addEventListener("click", event => {
  const anchor = event.target.closest("a");
  if (!anchor || event.defaultPrevented || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey || event.button !== 0 || anchor.target || anchor.hasAttribute("download")) return;
  const next = new URL(anchor.href);
  if (["file:","https:","http:"].includes(next.protocol) && next.pathname !== location.pathname) {
    loading.classList.add("busy");
    setTimeout(finishLoading, 5000);
  }
});

const dock = document.querySelector(".dock");
const photo = document.querySelector(".hero-photo");
const parallax = matchMedia("(min-width:701px) and (prefers-reduced-motion:no-preference)");
let scheduled = false;
function drawScroll() {
  dock.classList.toggle("compact", window.scrollY > 80);
  if (photo && parallax.matches && window.scrollY < 1200) {
    photo.style.setProperty("--parallax", Math.min(window.scrollY * .055, 13) + "px");
  }
  scheduled = false;
}
function queueScroll() {
  if (!scheduled) {
    scheduled = true;
    requestAnimationFrame(drawScroll);
  }
}
window.addEventListener("scroll", queueScroll, {passive:true});
drawScroll();

if ("IntersectionObserver" in window) {
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      entry.target.classList.add("in-view");
      observer.unobserve(entry.target);
    }
  }, {threshold:0.08});
  document.querySelectorAll(".section>h2,.service-card,.tiles article,.steps li,.quote,.address,.request,.directory h2").forEach(el => observer.observe(el));
  if (photo) {
    const observed = new Map([
      [document.querySelector(".cards")?.closest("section"), "services"],
      [document.querySelector(".hero"), "home"]
    ]);
    const active = new IntersectionObserver(entries => {
      for (const entry of entries) {
        const tab = dock.querySelector('[data-tab="' + observed.get(entry.target) + '"]');
        if (entry.isIntersecting) tab.setAttribute("aria-current", "location");
        else tab.removeAttribute("aria-current");
      }
    }, {rootMargin:"-12% 0px -28% 0px"});
    for (const section of observed.keys()) if (section) active.observe(section);
  }
}

document.querySelectorAll(".request").forEach(form => {
  const fields = form.querySelector("fieldset");
  const result = form.querySelector(".result");
  const groupInputs = Array.from(fields.querySelectorAll("[name=group]"));
  if (groupInputs.length) {
    const choices = [...fields.querySelectorAll("[name=service]")];
    function chooseGroup(group, preferred) {
      const matches = choices.filter(input => input.closest("label").dataset.group === group);
      choices.forEach(input => {
        const available = matches.includes(input);
        input.disabled = !available;
        input.closest("label").hidden = !available;
        input.checked = available && (input === preferred || matches.length === 1);
      });
      fields.querySelector(".service-options").hidden = false;
    }
    groupInputs.forEach(input => input.addEventListener("change", () => chooseGroup(input.value)));
    const requested = new URLSearchParams(location.search).get("service");
    const preferred = choices.find(input => input.value === requested);
    if (preferred) {
      const category = groupInputs.find(input => input.value === preferred.closest("label").dataset.group);
      category.checked = true;
      chooseGroup(category.value, preferred);
    }
  }
  setupAddress(form);
  fields.disabled = false;
  form.addEventListener("submit", event => {
    event.preventDefault();
    const data = new FormData(form);
    const review = document.createElement("p");
    review.textContent = [
      "Demo request ready for review",
      String(data.get("service")),
      [data.get("address"), data.get("city"), data.get("zip")].join(", "),
      data.get("name"),
      data.get("message"),
      "Your demo request is ready. For live service, call the local team."
    ].filter(Boolean).join("\n");
    const edit = document.createElement("button");
    edit.type = "button";
    edit.className = "button outline";
    edit.textContent = "Edit request";
    edit.addEventListener("click", () => {
      result.hidden = true;
      fields.hidden = false;
      (fields.querySelector("[name=service]:checked") || fields.querySelector("input")).focus();
    });
    const contacts = document.createElement("div");
    const email = document.createElement("a");
    email.href = "mailto:" + String(data.get("email")).split("@").map(encodeURIComponent).join("@");
    email.textContent = data.get("email");
    const phone = document.createElement("a");
    phone.href = "tel:+18435761100";
    phone.textContent = "Call 843-576-1100";
    contacts.className = "review-links";
    contacts.append(email, phone);
    result.replaceChildren(review, contacts, edit);
    fields.hidden = true;
    result.hidden = false;
    result.focus();
  });
});

const filter = document.querySelector("#filter");
function setupAddress(form) {
  const input = form.elements.address;
  const box = form.querySelector(".suggestions");
  const status = form.querySelector(".lookup-status");
  const local = [
    ["4230 Domino Avenue", "North Charleston", "29405"],
    ["355 Harrison Road", "Dorchester", "29437"]
  ];
  let matches = [], active = -1, timer, controller, revision = 0;
  function close() {
    clearTimeout(timer);
    revision++;
    controller?.abort();
    status.removeAttribute("aria-busy");
    status.textContent = "";
    box.hidden = true;
    input.setAttribute("aria-expanded", "false");
    input.removeAttribute("aria-activedescendant");
    active = -1;
  }
  function pick(index) {
    const [street, city, zip] = matches[index];
    input.value = street;
    form.elements.city.value = city;
    form.elements.zip.value = zip;
    close();
    status.textContent = "Address selected. Check the city and ZIP code.";
  }
  function show(rows) {
    matches = rows;
    active = -1;
    input.removeAttribute("aria-activedescendant");
    box.replaceChildren(...rows.map((row, index) => {
      const item = document.createElement("div");
      item.id = "suggestion-" + index;
      item.setAttribute("role", "option");
      item.setAttribute("aria-selected", "false");
      item.textContent = row.filter(Boolean).join(", ");
      item.addEventListener("pointerdown", event => event.preventDefault());
      item.addEventListener("click", () => pick(index));
      return item;
    }));
    box.hidden = !rows.length;
    input.setAttribute("aria-expanded", String(!!rows.length));
  }
  input.addEventListener("input", () => {
    close();
    const query = input.value.trim();
    if (query.length < 3) return;
    const key = revision;
    const cached = local.filter(row => row.join(" ").toLowerCase().includes(query.toLowerCase()));
    show(cached);
    timer = setTimeout(async () => {
      controller = new AbortController();
      const request = controller;
      const timeout = setTimeout(() => request.abort(), 4500);
      status.setAttribute("aria-busy", "true");
      status.textContent = "Looking up addresses…";
      try {
        const url = new URL("https://photon.komoot.io/api/");
        url.search = new URLSearchParams({q:query,lang:"en",limit:"6",bbox:"-83.36,32.02,-78.49,35.22",lat:"32.86",lon:"-80.00"});
        const response = await fetch(url, {signal:request.signal,referrerPolicy:"no-referrer"});
        if (!response.ok) throw Error("Lookup unavailable");
        const data = await response.json();
        if (key !== revision) return;
        const rows = [...cached];
        for (const {properties:p} of data.features) {
          if (!p.housenumber || !p.street || p.state !== "South Carolina") continue;
          const row = [[p.housenumber,p.street].join(" "),p.city || p.town || p.village || "",p.postcode || ""];
          if (!rows.some(other => other.join() === row.join())) rows.push(row);
        }
        show(rows);
        status.textContent = rows.length ? "Choose a suggestion or keep typing." : "No matches. You can enter the address manually.";
      } catch {
        if (key === revision) status.textContent = "Online lookup unavailable. You can enter the address manually.";
      } finally {
        clearTimeout(timeout);
        if (key === revision) status.removeAttribute("aria-busy");
      }
    }, 500);
  });
  input.addEventListener("blur", close);
  input.addEventListener("keydown", event => {
    if (box.hidden) return;
    if (event.key === "Escape") { close(); return; }
    if (event.key === "Enter" && active >= 0) {
      event.preventDefault();
      pick(active);
    } else if (event.key === "ArrowDown" || event.key === "ArrowUp") {
      event.preventDefault();
      active = active < 0 ? (event.key === "ArrowDown" ? 0 : matches.length - 1) : (active + (event.key === "ArrowDown" ? 1 : -1) + matches.length) % matches.length;
      [...box.children].forEach((el,index) => el.setAttribute("aria-selected",String(index === active)));
      input.setAttribute("aria-activedescendant",box.children[active].id);
      box.children[active].scrollIntoView({block:"nearest"});
    }
  });
}

const placePins = [...document.querySelectorAll(".map-pin")];
const listings = [...document.querySelectorAll("[data-location]")];
const streetMap = document.querySelector(".street-map");
function selectPlace(index) {
  placePins.forEach((pin,i) => pin.setAttribute("aria-pressed",String(i === index)));
  listings.forEach((listing,i) => listing.classList.toggle("selected",i === index));
}
placePins.forEach((pin,index) => pin.addEventListener("click", () => {
  selectPlace(index);
  streetMap.hidden = true;
  listings[index].querySelector(".map-show").focus({preventScroll:true});
  listings[index].scrollIntoView({block:"nearest"});
}));
document.querySelectorAll(".map-show").forEach((button,index) => {
  button.addEventListener("click", () => {
    selectPlace(index);
    const frame = document.createElement("iframe");
    const label = listings[index].querySelector("h3").textContent;
    frame.title = "Street map for " + label;
    frame.referrerPolicy = "no-referrer-when-downgrade";
    frame.src = "https://maps.google.com/maps?output=embed&q=" + encodeURIComponent(button.dataset.mapQuery);
    streetMap.hidden = false;
    streetMap.querySelector("h2").textContent = label;
    const message = streetMap.querySelector("p");
    message.textContent = "Loading street map…";
    const fallback = document.createElement("a");
    fallback.href = listings[index].querySelector('a[href*="google.com"]').href;
    fallback.textContent = "Open directions in Google Maps";
    const finish = () => { if (frame.isConnected) message.replaceChildren(fallback); };
    frame.addEventListener("load", finish, {once:true});
    setTimeout(finish, 5000);
    streetMap.querySelector(".map-frame").replaceChildren(frame);
    streetMap.scrollIntoView({block:"start"});
  });
});
if (listings.length) selectPlace(0);
if (filter) {
  const groups = Array.from(document.querySelectorAll(".directory"));
  filter.addEventListener("input", () => {
    const query = filter.value.trim().toLowerCase();
    let matches = 0;
    for (const group of groups) {
      let found = 0;
      for (const item of group.querySelectorAll(".rowlink")) {
        item.hidden = !item.textContent.toLowerCase().includes(query);
        if (!item.hidden) found++;
      }
      group.hidden = found === 0;
      matches += found;
    }
    document.querySelector("#matches").textContent = matches + (matches === 1 ? " page found" : " pages found");
  });
}
