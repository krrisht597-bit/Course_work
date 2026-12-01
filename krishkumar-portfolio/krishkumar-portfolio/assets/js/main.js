/*=============== SHOW & CLOSE MENU ===============*/
const navMenu = document.getElementById('nav-menu'),
      navToggle = document.getElementById('nav-toggle'),
      navClose = document.getElementById('nav-close')

if (navToggle) navToggle.addEventListener('click', () => navMenu.classList.add('show-menu'))
if (navClose) navClose.addEventListener('click', () => navMenu.classList.remove('show-menu'))

/*=============== REMOVE MOBILE MENU ON LINK CLICK ===============*/
document.querySelectorAll('.nav__link, .nav__contact').forEach(n =>
  n.addEventListener('click', () => navMenu.classList.remove('show-menu'))
)

/*=============== HOME TEXT CIRCULAR ===============*/
const homeText = document.getElementById('home-text')
if (homeText) {
  const chars = homeText.textContent.split('')
  const angle = 360 / chars.length
  homeText.textContent = ''
  chars.forEach((char, i) => {
    const span = document.createElement('span')
    span.textContent = char
    span.style.transform = `rotate(${i * angle}deg)`
    homeText.appendChild(span)
  })
}

/*=============== HOME TYPED JS ===============*/
if (typeof Typed !== 'undefined' && document.getElementById('home-typed')) {
  new Typed('#home-typed', {
    strings: ['Django Developer', 'Python Developer', 'REST API Builder', 'Web Developer'],
    typeSpeed: 70,
    backSpeed: 40,
    backDelay: 1800,
    loop: true
  })
}

/*=============== CHANGE HEADER STYLES ===============*/
const header = document.getElementById('header')
const scrollUp = document.getElementById('scroll-up')
const onScroll = () => {
  header.classList.toggle('blur-header', window.scrollY >= 50)
  if (scrollUp) scrollUp.classList.toggle('show-scroll', window.scrollY >= 350)
}
window.addEventListener('scroll', onScroll, { passive: true })
onScroll()

/*=============== SERVICES ACCORDION ===============*/
const serviceCards = document.querySelectorAll('.services__card')
serviceCards.forEach(card => {
  const btn = card.querySelector('.services__button')
  btn.addEventListener('click', () => {
    const isOpen = card.classList.contains('services-open')
    serviceCards.forEach(c => {
      c.classList.remove('services-open')
      c.querySelector('.services__button').setAttribute('aria-expanded', 'false')
    })
    if (!isOpen) {
      card.classList.add('services-open')
      btn.setAttribute('aria-expanded', 'true')
    }
  })
})

/*=============== CONTACT FORM ===============*/
const form = document.getElementById('contact-form'),
      statusEl = document.getElementById('contact-status'),
      sendBtn = document.getElementById('contact-button')
const MY_EMAIL = 'krrisht597@gmail.com'

const setStatus = (msg, type) => {
  statusEl.textContent = msg
  statusEl.className = 'contact__status ' + (type || '')
  clearTimeout(setStatus.t)
  setStatus.t = setTimeout(() => { statusEl.textContent = ''; statusEl.className = 'contact__status' }, 8000)
}

if (form) {
  form.addEventListener('submit', async (e) => {
    e.preventDefault()
    const name = form.user_name.value.trim(),
          email = form.user_email.value.trim(),
          message = form.user_message.value.trim()

    if (!name || !email || !message) return setStatus('Please fill in all fields ⚠️', 'err')
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return setStatus('Please enter a valid email ⚠️', 'err')
    if (form._honey.value) return // bot

    sendBtn.disabled = true
    try {
      // Works with no setup (FormSubmit). First message: confirm the activation email sent to the owner.
      const res = await fetch('https://formsubmit.co/ajax/' + MY_EMAIL, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify({
          name, email, message,
          _subject: 'New portfolio message from ' + name,
          _replyto: email,
          _template: 'table',
          _captcha: 'false'
        })
      })
      const data = await res.json()
      if (!res.ok || (data.success !== 'true' && data.success !== true)) throw new Error('send failed')
      setStatus('Message sent successfully ✅', 'ok')
      form.reset()
    } catch (err) {
      // Fallback: open the visitor's email app with the message pre-filled
      const subject = encodeURIComponent('Portfolio message from ' + name)
      const body = encodeURIComponent(message + '\n\n— ' + name + ' (' + email + ')')
      window.location.href = `mailto:${MY_EMAIL}?subject=${subject}&body=${body}`
      setStatus('Opening your email app to send the message ✉️', 'ok')
    } finally {
      sendBtn.disabled = false
    }
  })
}

/*=============== SCROLL SECTIONS ACTIVE LINK ===============*/
const sections = document.querySelectorAll('main section[id]')
const setActive = () => {
  const y = window.scrollY + 120
  sections.forEach(sec => {
    const link = document.querySelector('.nav__link[href="#' + sec.id + '"]')
    if (!link) return
    link.classList.toggle('active-link', y >= sec.offsetTop && y < sec.offsetTop + sec.offsetHeight)
  })
}
window.addEventListener('scroll', setActive, { passive: true })
setActive()

/*=============== CUSTOM CURSOR ===============*/
const cursor = document.querySelector('.cursor')
if (cursor && window.matchMedia('(hover: hover) and (pointer: fine)').matches) {
  let mouseX = 0, mouseY = 0, posX = 0, posY = 0
  document.addEventListener('mousemove', e => { mouseX = e.clientX; mouseY = e.clientY })
  const follow = () => {
    posX += (mouseX - posX) * 0.18
    posY += (mouseY - posY) * 0.18
    cursor.style.transform = `translate(${posX - 14}px, ${posY - 14}px)`
    requestAnimationFrame(follow)
  }
  follow()
  document.querySelectorAll('a, button').forEach(el => {
    el.addEventListener('mouseenter', () => cursor.classList.add('hide'))
    el.addEventListener('mouseleave', () => cursor.classList.remove('hide'))
  })
}

/*=============== FOOTER YEAR ===============*/
const yearEl = document.getElementById('year')
if (yearEl) yearEl.textContent = new Date().getFullYear()

/*=============== SCROLLREVEAL ANIMATION ===============*/
if (typeof ScrollReveal !== 'undefined' && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const sr = ScrollReveal({ origin: 'top', distance: '60px', duration: 2000, delay: 200 })
  sr.reveal('.home__data, .home__image, .about__title, .about__data, .section__title, .services__description, .skills__description')
  sr.reveal('.work__card, .education__card, .skills__content', { origin: 'bottom', interval: 120 })
  sr.reveal('.services__card, .contact__card', { origin: 'right', interval: 120 })
  sr.reveal('.contact__form', { origin: 'left' })
  sr.reveal('.footer__container', { origin: 'bottom' })
}
