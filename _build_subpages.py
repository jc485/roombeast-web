#!/usr/bin/env python3
"""Generate the 4 sub-pages (agencia, hotel, empresa, integraciones) in v3 style."""
import os, re

# Pull CSS block from index.html so we don't duplicate
src = open(os.path.join(os.path.dirname(__file__), 'index.html')).read()
m = re.search(r'<style>\s*\n?\s*:root', src)
css_start = src.find('<style>', m.start()-200)
css_end = src.find('</style>', css_start) + len('</style>')
CSS = src[css_start:css_end]

NAV = '''<!-- ===== NAVBAR ===== -->
<nav class="nav">
  <div class="nav__inner">
    <a href="./index.html" class="nav__logo">
      <img src="./assets/img/Logo RoomBeast Chile.png" alt="RoomBeast" />
    </a>
    <ul class="nav__links">
      <li><a href="./soy-agencia.html">Agencias</a></li>
      <li><a href="./soy-hotel.html">Hoteles</a></li>
      <li><a href="./soy-empresa.html">Empresas</a></li>
      <li><a href="./integraciones.html">Integraciones</a></li>
      <li><a href="./index.html#pricing">SaaS Pricing</a></li>
      <li><a href="./marketplace.html">Marketplace</a></li>
    </ul>
    <div class="nav__cta">
      <a href="./index.html#demo" class="btn btn--ghost">Hablar con ventas</a>
      <a href="https://cotizador.roombeast.com" class="btn btn--primary">Cotizar mi plan</a>
      <button class="nav__burger" aria-label="Menu" id="burger">
        <span></span><span></span><span></span>
      </button>
    </div>
  </div>
</nav>

<div class="mobile-menu" id="mobileMenu">
  <ul>
    <li><a href="./soy-agencia.html">Agencias</a></li>
    <li><a href="./soy-hotel.html">Hoteles</a></li>
    <li><a href="./soy-empresa.html">Empresas</a></li>
    <li><a href="./integraciones.html">Integraciones</a></li>
    <li><a href="./index.html#pricing">SaaS Pricing</a></li>
      <li><a href="./marketplace.html">Marketplace</a></li>
    <li><a href="./index.html#demo">Hablar con ventas</a></li>
  </ul>
  <a href="https://cotizador.roombeast.com" class="btn btn--primary btn--lg">Cotizar mi plan →</a>
</div>
'''

FOOTER = '''<!-- ===== FOOTER ===== -->
<footer>
  <div class="footer__inner">
    <div class="footer__brand">
      <img src="./assets/img/Logo RoomBeast Chile.png" alt="RoomBeast" />
      <p>Marketplace B2B hotelero con acceso sin costo y SaaS para agencias, empresas y mayoristas. 12,000+ hoteles en Chile, Colombia, Perú y Argentina.</p>
    </div>
    <div>
      <h5>Producto</h5>
      <ul>
        <li><a href="./soy-agencia.html">Para agencias</a></li>
        <li><a href="./soy-hotel.html">Para hoteles</a></li>
        <li><a href="./soy-empresa.html">Para empresas</a></li>
        <li><a href="./integraciones.html">Integraciones</a></li>
      </ul>
    </div>
    <div>
      <h5>Acción</h5>
      <ul>
        <li><a href="https://cotizador.roombeast.com">Cotizar mi plan</a></li>
        <li><a href="./index.html#pricing">SaaS Pricing</a></li>
      <li><a href="./marketplace.html">Marketplace</a></li>
        <li><a href="./index.html#demo">Pedir demo</a></li>
        <li><a href="mailto:jc@roombeast.com">Contacto</a></li>
      </ul>
    </div>
    <div>
      <h5>Empresa</h5>
      <ul>
        <li><a href="./index.html">Home</a></li>
        <li><a href="/privacidad">Privacidad</a></li>
      </ul>
    </div>
  </div>
  <div class="footer__bottom">
    <span>© 2026 RoomBeast. Hecho en LATAM.</span>
    <span>Santiago · Bogotá · Lima · Buenos Aires</span>
  </div>
</footer>

<!-- WhatsApp floating -->
<a href="https://wa.me/56936784091" target="_blank" rel="noopener" class="wa-float" aria-label="WhatsApp">
  <svg viewBox="0 0 24 24"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.297-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>
</a>

<script>
  const burger = document.getElementById('burger');
  const mobileMenu = document.getElementById('mobileMenu');
  if (burger && mobileMenu) {
    burger.addEventListener('click', () => {
      const isOpen = mobileMenu.classList.toggle('open');
      burger.classList.toggle('open', isOpen);
      document.body.classList.toggle('menu-open', isOpen);
    });
    mobileMenu.querySelectorAll('a').forEach(a => a.addEventListener('click', () => {
      mobileMenu.classList.remove('open');
      burger.classList.remove('open');
      document.body.classList.remove('menu-open');
    }));
  }
  document.querySelectorAll('.faq__item').forEach(item => {
    item.querySelector('.faq__q').addEventListener('click', () => item.classList.toggle('open'));
  });
  const io = new IntersectionObserver((entries) => {
    entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { threshold: 0.12 });
  document.querySelectorAll('.reveal').forEach(el => io.observe(el));
</script>

<script type="text/javascript" id="hs-script-loader" async defer src="//js.hs-scripts.com/51354334.js"></script>
</body>
</html>
'''

def page(title, description, body):
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>{title}</title>
<meta name="description" content="{description}" />
<link rel="icon" href="/favicon.ico" sizes="any" />
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png" />
<link rel="apple-touch-icon" href="/apple-touch-icon.png" />
<link rel="icon" type="image/png" href="./assets/img/octopus-fav.png" />
<link rel="shortcut icon" href="./assets/img/octopus-fav.png" />
<link rel="apple-touch-icon" href="./assets/img/octopus-fav.png" />
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
{CSS}
<!-- Google Ads gtag.js + conversion (NO EDITAR el label a mano: vive aquí en la plantilla) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=AW-18156372116"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'AW-18156372116');

  // Fire Google Ads conversion when HubSpot form is submitted
  window.addEventListener('message', function(event) {{
    if (event.data && event.data.type === 'hsFormCallback' && event.data.eventName === 'onFormSubmitted') {{
      gtag('event', 'conversion', {{'send_to': 'AW-18156372116/XbqVCMiH3LEcEJSB0dFD', 'value': 50.0, 'currency': 'USD', 'transport_type': 'beacon'}});
    }}
  }});
</script>
</head>
<body>
{NAV}
{body}
{FOOTER}'''

# ============ SOY AGENCIA ============
agencia_body = '''
<!-- HERO -->
<section class="hero">
  <div class="hero__inner">
    <div class="hero__badge"><span class="dot"></span><span>Para agencias de viaje B2B</span></div>
    <h1>Reemplaza Excel, mail y planillas por <span class="grad">una plataforma</span> de reservas moderna.</h1>
    <p class="hero__sub">RoomBeast es el sistema que tu agencia debería tener: catálogo de 12,000+ hoteles, margen configurable por agente, dashboards de pickup en vivo y API para integrar con tu CRM.</p>
    <div class="hero__ctas">
      <a href="https://cotizador.roombeast.com" class="btn btn--primary btn--lg">Cotizar mi plan en 30 segundos<span>→</span></a>
      <a href="./index.html#demo" class="btn btn--outline btn--lg">Quiero una demo</a>
    </div>
    <p class="hero__trust">Setup en menos de 24h · Sin tarjeta · Multi-usuario incluido</p>
    <div class="hero__stats">
      <div class="stat"><div class="stat__num">80%</div><div class="stat__label">Menos tiempo en operación</div></div>
      <div class="stat"><div class="stat__num">70%</div><div class="stat__label">Menos tiempo manual</div></div>
      <div class="stat"><div class="stat__num">30s</div><div class="stat__label">Cotización end-to-end</div></div>
      <div class="stat"><div class="stat__num">∞</div><div class="stat__label">Usuarios ilimitados</div></div>
    </div>
  </div>
</section>

<!-- PROBLEM/SOLUTION -->
<section class="sec" style="background: var(--bg-soft);">
  <div class="sec__inner">
    <div class="sec__head reveal">
      <div class="sec__eyebrow">El problema</div>
      <h2 class="sec__title">Cotizar manual no escala con tu agencia.</h2>
      <p class="sec__sub">Cada minuto en mails con hoteles es un minuto que tu equipo no usa para cerrar más reservas.</p>
    </div>
    <div class="compare reveal">
      <div class="compare__card compare__card--bad">
        <div class="compare__label">Sin RoomBeast</div>
        <h3>4 horas por reserva</h3>
        <ul>
          <li>Buscar contactos de hoteles en planillas</li>
          <li>Mail a 8-12 hoteles, esperar respuestas</li>
          <li>Armar comparativa manual en Excel</li>
          <li>Re-cotizar si el cliente cambia fechas</li>
          <li>Reconciliar facturas hotel por hotel</li>
        </ul>
      </div>
      <div class="compare__card compare__card--good">
        <div class="compare__label">Con RoomBeast</div>
        <h3>30 segundos por reserva</h3>
        <ul>
          <li>Búsqueda con filtros (destino, fechas, política)</li>
          <li>Tarifas mayoristas pre-negociadas al instante</li>
          <li>Margen configurable por agente o cliente</li>
          <li>Re-cotización en 1 click</li>
          <li>Facturación electrónica por reserva</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<!-- FEATURES -->
<section class="sec">
  <div class="sec__inner">
    <div class="sec__head reveal">
      <div class="sec__eyebrow">Capacidades</div>
      <h2 class="sec__title">Diseñado para tu workflow.</h2>
      <p class="sec__sub">Las funcionalidades que importan en una agencia de tamaño medio o enterprise.</p>
    </div>
    <div class="features">
      <div class="feat reveal"><div class="feat__icon">👥</div><h4>Multi-usuario sin límite</h4><p>Roles configurables: admin, sales, finanzas, view-only. Cada agente con su pipeline, sus clientes y su margen.</p></div>
      <div class="feat reveal"><div class="feat__icon">📈</div><h4>Margen dinámico</h4><p>Configura márgenes por agente, segmento o cliente final. Plataforma calcula precios de venta automáticamente.</p></div>
      <div class="feat reveal"><div class="feat__icon">📊</div><h4>Dashboards de pickup</h4><p>Producción por agente, conversión por origen, margen por destino. Cohortes de retención de cliente.</p></div>
      <div class="feat reveal"><div class="feat__icon">🔄</div><h4>CRM sync</h4><p>Webhooks a HubSpot/Salesforce. Cada cotización, reserva y cancelación llega a tu pipeline en tiempo real.</p></div>
      <div class="feat reveal"><div class="feat__icon">📄</div><h4>Cotizaciones brandeadas</h4><p>PDF con logo, contactos y branding de tu agencia. Personalizable por mercado.</p></div>
      <div class="feat reveal"><div class="feat__icon">💳</div><h4>Facturación electrónica</h4><p>Factura por reserva con desglose por hotel. XML/PDF listo para tu ERP. Reconciliación automática.</p></div>
    </div>
  </div>
</section>

<!-- NUMBERS -->
<section class="numbers reveal">
  <div class="numbers__inner">
    <div><div class="num__big">80%</div><div class="num__label">Reducción de tiempos en operación hotelera y procesamiento de reservas.</div></div>
    <div><div class="num__big">10X</div><div class="num__label">Más reservas por agente al mes con el mismo headcount.</div></div>
    <div><div class="num__big">24h</div><div class="num__label">Setup completo desde firma de contrato a primer uso productivo.</div></div>
  </div>
</section>

<!-- FAQ -->
<section class="sec">
  <div class="sec__inner">
    <div class="sec__head reveal">
      <div class="sec__eyebrow">Preguntas frecuentes</div>
      <h2 class="sec__title">Lo que pregunta tu equipo.</h2>
    </div>
    <div class="faq__list">
      <div class="faq__item reveal"><button class="faq__q"><span>¿Puedo importar mi base de hoteles preferidos?</span><span>+</span></button><div class="faq__a">Sí. Importas CSV con tus hoteles preferidos y RoomBeast los muestra primero en las búsquedas. También configurás tarifas custom que negociaste por fuera.</div></div>
      <div class="faq__item reveal"><button class="faq__q"><span>¿Cómo manejan la facturación?</span><span>+</span></button><div class="faq__a">Facturación electrónica por reserva, con desglose por hotel y XML/PDF válido para tu ERP. Sin perseguir la factura de cada hotel por separado.</div></div>
      <div class="faq__item reveal"><button class="faq__q"><span>¿Mi agencia es muy chica/grande para RoomBeast?</span><span>+</span></button><div class="faq__a">Tenemos clientes desde 2 hasta 80+ agentes. El plan Starter está pensado para agencias chicas y el Enterprise para operaciones grandes con API. El cotizador te dice cuál te queda.</div></div>
      <div class="faq__item reveal"><button class="faq__q"><span>¿Tengo que firmar exclusividad con RoomBeast?</span><span>+</span></button><div class="faq__a">No. Podés seguir usando channel managers o PMS, otros mayoristas o reservar directo en paralelo. La idea es que RoomBeast sea tu canal principal porque te conviene, no porque te obligamos.</div></div>
    </div>
  </div>
</section>

<!-- FINAL CTA -->
<section class="final" id="demo">
  <div class="final__inner reveal">
    <h2>Tu próxima cotización en 30 segundos.</h2>
    <p>Vemos juntos los números de tu agencia y te mostramos exactamente cuánto ahorrarías con RoomBeast.</p>
    <div class="hero__ctas">
      <a href="https://cotizador.roombeast.com" class="btn btn--primary btn--lg">Cotizar mi plan</a>
      <a href="mailto:jc@roombeast.com?subject=Demo%20para%20agencia" class="btn btn--outline btn--lg">Agendar demo</a>
    </div>
  </div>
</section>
'''

# ============ SOY HOTEL ============
hotel_body = '''
<!-- HERO -->
<section class="hero">
  <div class="hero__inner">
    <div class="hero__badge"><span class="dot"></span><span>Para hoteles y cadenas hoteleras</span></div>
    <h1>Venta B2B en LATAM <span class="grad">sin costo ni comisiones</span> para el hotel.</h1>
    <p class="hero__sub">Conectá tu inventario una sola vez (vía channel manager o API) y empezá a recibir demanda B2B de las principales agencias de LATAM. Sin costo de incorporación. Sin exclusividad.</p>
    <div class="hero__ctas">
      <a href="#contacto" class="btn btn--primary btn--lg">Quiero sumar mi hotel<span>→</span></a>
      <a href="./index.html#demo" class="btn btn--outline btn--lg">Hablar con ventas</a>
    </div>
    <p class="hero__trust">Onboarding gratuito · Sin exclusividad · Pagos a 30 días</p>
    <div class="hero__stats">
      <div class="stat"><div class="stat__num">1.5M+</div><div class="stat__label">Reservas procesadas</div></div>
      <div class="stat"><div class="stat__num">4</div><div class="stat__label">Países: CL, CO, PE y AR</div></div>
      <div class="stat"><div class="stat__num">0%</div><div class="stat__label">Comisión al hotel</div></div>
      <div class="stat"><div class="stat__num">$0</div><div class="stat__label">Setup fee</div></div>
    </div>
  </div>
</section>

<!-- PROBLEM/SOLUTION -->
<section class="sec" style="background: var(--bg-soft);">
  <div class="sec__inner">
    <div class="sec__head reveal">
      <div class="sec__eyebrow">El problema de distribución B2B</div>
      <h2 class="sec__title">Demasiados canales, demasiado trabajo manual.</h2>
      <p class="sec__sub">Cada canal nuevo trae más tarea de operación y reconciliación. RoomBeast unifica.</p>
    </div>
    <div class="compare reveal">
      <div class="compare__card compare__card--bad">
        <div class="compare__label">Canales B2B tradicionales</div>
        <h3>Fragmentación operativa</h3>
        <ul>
          <li>Extranet de cada wholesaler (tarifas, stock, restricciones)</li>
          <li>Doble entrada de inventario en planillas Excel</li>
          <li>Comisiones distintas por canal, difíciles de reconciliar</li>
          <li>Tiempos de pago variables (30, 45, 60 días)</li>
          <li>Sin visibilidad de quién compra ni a qué tarifa final</li>
        </ul>
      </div>
      <div class="compare__card compare__card--good">
        <div class="compare__label">Con RoomBeast</div>
        <h3>Un solo canal, modelo claro</h3>
        <ul>
          <li>Conexión vía channel manager o API: cero doble entrada</li>
          <li>Sin costos ni comisiones para el hotel</li>
          <li>Pagos a 30 días, calendario fijo</li>
          <li>Dashboard de demand: qué agencias compran y a qué precio</li>
          <li>Sin exclusividad: seguís en otros canales si querés</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<!-- HOW IT WORKS -->
<section class="sec">
  <div class="sec__inner">
    <div class="sec__head reveal">
      <div class="sec__eyebrow">Cómo te conectamos</div>
      <h2 class="sec__title">De firma a primera reserva en 7 días.</h2>
      <p class="sec__sub">Sin equipo de tecnología propio en tu hotel: nosotros hacemos el trabajo de integración.</p>
    </div>
    <div class="steps">
      <div class="step reveal"><div class="step__num">1</div><h3>Conexión técnica</h3><p>Te conectamos vía channel manager (SiteMinder, TravelClick, FNS Rooms, Cloudbeds, Rategain) o API directa con tu PMS. Tu equipo de reservas no toca nada.</p></div>
      <div class="step reveal"><div class="step__num">2</div><h3>Setup comercial</h3><p>Definimos tu wholesale rate, márgenes y políticas. Onboarding de 30 min con tu Revenue Manager.</p></div>
      <div class="step reveal"><div class="step__num">3</div><h3>Live + monitoring</h3><p>Tu inventario activo en la red. Dashboard con métricas de demand, conversión y reservas en vivo.</p></div>
    </div>
  </div>
</section>

<!-- FEATURES -->
<section class="sec" style="background: var(--bg-soft);">
  <div class="sec__inner">
    <div class="sec__head reveal">
      <div class="sec__eyebrow">Lo que recibes</div>
      <h2 class="sec__title">Distribución sin overhead operativo.</h2>
    </div>
    <div class="features">
      <div class="feat reveal"><div class="feat__icon">🔗</div><h4>Integración nativa</h4><p>SiteMinder, TravelClick, FNS Rooms, Cloudbeds, Argo, Opera y más. Si tu CM no está, lo integramos por API.</p></div>
      <div class="feat reveal"><div class="feat__icon">📊</div><h4>Dashboard de demand</h4><p>Qué agencias compran, qué destinos demandan, qué tarifas convierten. Inteligencia comercial real.</p></div>
      <div class="feat reveal"><div class="feat__icon">💸</div><h4>Pagos a 30 días</h4><p>Calendario fijo de pagos, no variable. Sin descuentos por pronto pago. Sin retenciones sorpresa.</p></div>
      <div class="feat reveal"><div class="feat__icon">🎯</div><h4>Sin costos ni comisiones</h4><p>RoomBeast no cobra al hotel. Mantenés el 100% de la tarifa negociada. Nuestro revenue viene del lado de las agencias compradoras.</p></div>
      <div class="feat reveal"><div class="feat__icon">📈</div><h4>Yield-friendly</h4><p>Ajustás tarifas y restricciones desde tu CM. RoomBeast respeta tu estrategia de yield.</p></div>
      <div class="feat reveal"><div class="feat__icon">🆓</div><h4>Sin setup fee</h4><p>Cero costo de incorporación. Cobramos solo cuando vendemos. Skin in the game.</p></div>
    </div>
  </div>
</section>

<!-- FAQ -->
<section class="sec">
  <div class="sec__inner">
    <div class="sec__head reveal">
      <div class="sec__eyebrow">Preguntas frecuentes</div>
      <h2 class="sec__title">Lo que preguntan los hoteles.</h2>
    </div>
    <div class="faq__list">
      <div class="faq__item reveal"><button class="faq__q"><span>¿Mi channel manager actual sirve?</span><span>+</span></button><div class="faq__a">Lo más probable es que sí. Tenemos integración nativa con SiteMinder, TravelClick, FNS Rooms, Cloudbeds, Rategain, y muchos más. Si tu CM no está en la lista, lo conectamos vía API REST en 1-2 semanas sin costo para ti.</div></div>
      <div class="faq__item reveal"><button class="faq__q"><span>¿Hay exclusividad o restricciones?</span><span>+</span></button><div class="faq__a">No. Seguís vendiendo en Booking, Expedia, channel managers o PMS y otros wholesalers. RoomBeast suma un canal B2B, no reemplaza tu mix.</div></div>
      <div class="faq__item reveal"><button class="faq__q"><span>¿Cuánto me cobra RoomBeast?</span><span>+</span></button><div class="faq__a">$0. RoomBeast no cobra costos ni comisiones al hotel. Nuestro modelo se basa en el lado de las agencias compradoras, no en cobrarte a ti. Mantienes el 100% de la tarifa que negocias.</div></div>
      <div class="faq__item reveal"><button class="faq__q"><span>¿Cuándo cobro las reservas?</span><span>+</span></button><div class="faq__a">Pagos mensuales con calendario fijo. RoomBeast paga a 30 días del check-out. Reconciliación mensual con detalle por reserva.</div></div>
    </div>
  </div>
</section>

<!-- FINAL CTA -->
<section class="final" id="contacto">
  <div class="final__inner reveal">
    <h2>Sumá tu hotel a la red B2B más grande de LATAM.</h2>
    <p>Te mostramos en 15 minutos cuántas reservas podrías recibir según tu mercado y tu pricing actual.</p>
    <div class="hero__ctas">
      <a href="mailto:jc@roombeast.com?subject=Quiero%20sumar%20mi%20hotel" class="btn btn--primary btn--lg">Sumar mi hotel</a>
      <a href="./index.html#demo" class="btn btn--outline btn--lg">Hablar con ventas</a>
    </div>
  </div>
</section>
'''

# ============ SOY EMPRESA ============
empresa_body = '''
<!-- HERO -->
<section class="hero">
  <div class="hero__inner">
    <div class="hero__badge"><span class="dot"></span><span>Para empresas con corporate travel</span></div>
    <h1>Tu política de viaje, <span class="grad">codificada en una plataforma.</span> Una sola factura.</h1>
    <p class="hero__sub">RoomBeast es la tecnología que tu empresa necesita: políticas configurables, tarifas mayoristas pre-negociadas, autorización por flujo y facturación electrónica lista para finanzas. Visibilidad total del gasto en viajes.</p>
    <div class="hero__ctas">
      <a href="#contacto" class="btn btn--primary btn--lg">Pedir cotización corporate<span>→</span></a>
      <a href="./index.html#demo" class="btn btn--outline btn--lg">Quiero una demo</a>
    </div>
    <p class="hero__trust">Setup en una semana · Sin minimum spend · Onboarding incluido</p>
    <div class="hero__stats">
      <div class="stat"><div class="stat__num">15-25%</div><div class="stat__label">Ahorro promedio en hoteles</div></div>
      <div class="stat"><div class="stat__num">$0</div><div class="stat__label">Acceso al marketplace</div></div>
      <div class="stat"><div class="stat__num">100%</div><div class="stat__label">Compliance con tu política</div></div>
      <div class="stat"><div class="stat__num">∞</div><div class="stat__label">Viajeros incluidos</div></div>
    </div>
  </div>
</section>

<!-- PROBLEM/SOLUTION -->
<section class="sec" style="background: var(--bg-soft);">
  <div class="sec__inner">
    <div class="sec__head reveal">
      <div class="sec__eyebrow">El problema del corporate travel</div>
      <h2 class="sec__title">Excel y OTAs no son una política de viajes.</h2>
      <p class="sec__sub">Sin la tecnología adecuada, cada viajero negocia su propia tarifa y finanzas reconcilia tickets a mano.</p>
    </div>
    <div class="compare reveal">
      <div class="compare__card compare__card--bad">
        <div class="compare__label">Sin tecnología</div>
        <h3>Caos administrativo</h3>
        <ul>
          <li>Cada viajero reserva en sitios distintos</li>
          <li>Sin control de gasto antes del checkout</li>
          <li>Tickets a reembolsar uno por uno</li>
          <li>Política de viaje en un PDF que nadie lee</li>
          <li>Visibilidad cero de gasto consolidado</li>
        </ul>
      </div>
      <div class="compare__card compare__card--good">
        <div class="compare__label">Con RoomBeast</div>
        <h3>Operación corporativa moderna</h3>
        <ul>
          <li>Tus viajeros reservan dentro de la plataforma</li>
          <li>Política codificada: límites, ciudades, autorización</li>
          <li>Tarifas mayoristas pre-negociadas (15-25% menos)</li>
          <li>Facturación electrónica por reserva para finanzas</li>
          <li>Dashboard de gasto por área, viajero y proyecto</li>
        </ul>
      </div>
    </div>
  </div>
</section>

<!-- FEATURES -->
<section class="sec">
  <div class="sec__inner">
    <div class="sec__head reveal">
      <div class="sec__eyebrow">Capacidades</div>
      <h2 class="sec__title">Tu política de viaje, ejecutable.</h2>
    </div>
    <div class="features">
      <div class="feat reveal"><div class="feat__icon">📋</div><h4>Policy engine</h4><p>Límite máximo por noche según ciudad, categoría de hotel preferida, antelación mínima, ventana de reserva. Todo configurable.</p></div>
      <div class="feat reveal"><div class="feat__icon">✅</div><h4>Flujos de aprobación</h4><p>Reservas fuera de política requieren aprobación de líder o finanzas. Slack/Teams notification incluido.</p></div>
      <div class="feat reveal"><div class="feat__icon">👥</div><h4>RBAC granular</h4><p>Roles: traveler, manager, finance, admin. Cada uno ve y hace lo que corresponde. SSO con tu IdP.</p></div>
      <div class="feat reveal"><div class="feat__icon">🧾</div><h4>Facturación electrónica</h4><p>Factura por reserva con desglose por área, proyecto y viajero. XML/PDF listo para tu ERP.</p></div>
      <div class="feat reveal"><div class="feat__icon">📊</div><h4>Spend analytics</h4><p>Gasto por destino, por área, por persona. Comparativo año-contra-año. Detección de outliers automática.</p></div>
      <div class="feat reveal"><div class="feat__icon">🌎</div><h4>Cobertura regional</h4><p>12,000+ hoteles con tarifa B2B en Chile, Colombia, Perú y Argentina.</p></div>
    </div>
  </div>
</section>

<!-- NUMBERS -->
<section class="numbers reveal">
  <div class="numbers__inner">
    <div><div class="num__big">15-25%</div><div class="num__label">Ahorro promedio en costos de hotel en clientes corporate.</div></div>
    <div><div class="num__big">100%</div><div class="num__label">Compliance con tu política de viajes, garantizado por la plataforma.</div></div>
    <div><div class="num__big">8h/mes</div><div class="num__label">Tiempo ahorrado en finanzas por mes (reconciliación, reembolsos).</div></div>
  </div>
</section>

<!-- FAQ -->
<section class="sec">
  <div class="sec__inner">
    <div class="sec__head reveal">
      <div class="sec__eyebrow">Preguntas frecuentes</div>
      <h2 class="sec__title">Lo que pregunta el área de finanzas y travel.</h2>
    </div>
    <div class="faq__list">
      <div class="faq__item reveal"><button class="faq__q"><span>¿Cuánto tarda implementar nuestra política en la plataforma?</span><span>+</span></button><div class="faq__a">1-2 semanas en promedio. Tomamos tu política actual (PDF/Notion/wiki), la traducimos a reglas configurables y te entregamos la plataforma con tu política ya activa. Cambios después son self-service.</div></div>
      <div class="faq__item reveal"><button class="faq__q"><span>¿Se integra con nuestro ERP?</span><span>+</span></button><div class="faq__a">Sí. Generamos XML/CSV de factura que importas directo a SAP, Oracle, Defontana, Bsale o el ERP que uses. También tenemos API REST para integración bidireccional con sistemas de gestión.</div></div>
      <div class="faq__item reveal"><button class="faq__q"><span>¿Qué pasa si un viajero quiere algo fuera de política?</span><span>+</span></button><div class="faq__a">La plataforma permite la reserva pero la marca como "out-of-policy" y dispara aprobación al manager directo. Si el manager aprueba, se procesa. Auditable end-to-end.</div></div>
      <div class="faq__item reveal"><button class="faq__q"><span>¿Hay minimum spend o permanencia?</span><span>+</span></button><div class="faq__a">No. Plan mes a mes, cancelas cuando quieras. Solo Enterprise tiene compromiso anual a cambio de descuento por volumen. Contáctanos para armar una propuesta ajustada al volumen de tu empresa.</div></div>
    </div>
  </div>
</section>

<!-- FINAL CTA -->
<section class="final" id="contacto">
  <div class="final__inner reveal">
    <h2>Tu empresa merece una tecnología que entienda LATAM.</h2>
    <p>15 minutos para entender tu volumen y armar una propuesta corporate concreta para tu equipo de finanzas.</p>
    <div class="hero__ctas">
      <a href="mailto:jc@roombeast.com?subject=Cotización%20corporate%20RoomBeast" class="btn btn--primary btn--lg">Pedir cotización</a>
      <a href="./index.html#demo" class="btn btn--outline btn--lg">Agendar demo</a>
    </div>
  </div>
</section>
'''

# ============ INTEGRACIONES ============
integraciones_body = '''
<!-- HERO -->
<section class="hero">
  <div class="hero__inner">
    <div class="hero__badge"><span class="dot"></span><span>API Partners Program</span></div>
    <h1>Conectá tu producto a la <span class="grad">red B2B hotelera</span> más grande de LATAM.</h1>
    <p class="hero__sub">Si construís un CRM, tecnología corporate, channel manager o cualquier producto travel-tech: integrar RoomBeast por API te da inventario, pricing y bookings de 12,000+ hoteles desde el día 1. Sin tener que negociar contratos con cada hotel.</p>
    <div class="hero__ctas">
      <a href="#partners" class="btn btn--primary btn--lg">Solicitar acceso API<span>→</span></a>
      <a href="#docs" class="btn btn--outline btn--lg">Ver documentación</a>
    </div>
    <p class="hero__trust">Sandbox gratuito · SDKs JS/Python · Revenue share disponible</p>
    <div class="hero__stats">
      <div class="stat"><div class="stat__num">12K+</div><div class="stat__label">Hoteles vía API</div></div>
      <div class="stat"><div class="stat__num">&lt;200ms</div><div class="stat__label">Latencia search</div></div>
      <div class="stat"><div class="stat__num">99.9%</div><div class="stat__label">SLA uptime</div></div>
      <div class="stat"><div class="stat__num">REST</div><div class="stat__label">API + Webhooks</div></div>
    </div>
  </div>
</section>

<!-- WHO IS THIS FOR -->
<section class="sec" style="background: var(--bg-soft);">
  <div class="sec__inner">
    <div class="sec__head reveal">
      <div class="sec__eyebrow">Para quién</div>
      <h2 class="sec__title">Si tu producto toca hoteles, te conviene integrar.</h2>
      <p class="sec__sub">Te ahorrás el trabajo de hablar con miles de hoteles y manejar tarifas, contratos y conexiones.</p>
    </div>
    <div class="features">
      <div class="feat reveal"><div class="feat__icon">🛒</div><h4>Tecnologías corporate</h4><p>Sumá inventario hotelero pre-negociado a tu producto de corporate travel sin negociar con cada cadena.</p></div>
      <div class="feat reveal"><div class="feat__icon">📅</div><h4>CRMs y booking engines</h4><p>Embebé búsqueda y reserva de hoteles directo en tu producto. Tu UX, nuestro motor de pricing.</p></div>
      <div class="feat reveal"><div class="feat__icon">🏨</div><h4>Channel managers</h4><p>Conectá tus hoteles a la red B2B de agencias y empresas de RoomBeast. Onboarding técnico desde tu lado.</p></div>
      <div class="feat reveal"><div class="feat__icon">📊</div><h4>Consultoras travel</h4><p>Si gestionás programa de viaje de clientes corporate, conectá RoomBeast como tu motor de bookings.</p></div>
      <div class="feat reveal"><div class="feat__icon">🌐</div><h4>OTAs nicho</h4><p>Si tenés una OTA vertical (eventos, deportes, congresos), conectá nuestra red hotelera B2B.</p></div>
      <div class="feat reveal"><div class="feat__icon">🤝</div><h4>Affiliates y resellers</h4><p>Vendé bajo tu marca con white-label. Comisión transparente. Soporte L2 incluido.</p></div>
    </div>
  </div>
</section>

<!-- API CAPABILITIES -->
<section class="sec" id="docs">
  <div class="sec__inner">
    <div class="sec__head reveal">
      <div class="sec__eyebrow">API capabilities</div>
      <h2 class="sec__title">REST API. Webhooks. SDKs. Sandbox.</h2>
      <p class="sec__sub">Todo lo que un equipo de tech necesita para integrar rápido y sin sorpresas en producción.</p>
    </div>
    <div class="steps">
      <div class="step reveal"><div class="step__num">1</div><h3>Search & Quote</h3><p>POST /search con filtros (destino, fechas, ocupación). Devuelve hoteles con disponibilidad e pricing en tiempo real. p95 &lt;400ms.</p></div>
      <div class="step reveal"><div class="step__num">2</div><h3>Book & Cancel</h3><p>POST /bookings con idempotency key. Confirmación atómica. POST /bookings/:id/cancel respeta políticas del hotel automáticamente.</p></div>
      <div class="step reveal"><div class="step__num">3</div><h3>Webhooks</h3><p>Eventos push de booking.confirmed, booking.cancelled, booking.modified, payment.processed. HMAC-signed.</p></div>
    </div>
  </div>
</section>

<!-- PROGRAM TIERS -->
<section class="sec" style="background: var(--bg-soft);">
  <div class="sec__inner">
    <div class="sec__head reveal">
      <div class="sec__eyebrow">Programa de partners</div>
      <h2 class="sec__title">Niveles según cómo nos integres.</h2>
    </div>
    <div class="audiences">
      <div class="aud reveal">
        <div class="aud__label">Tier 1</div>
        <h4>Self-serve</h4>
        <p>API + sandbox + documentación. Vos integrás, vos vendés. Comisión estándar por reserva.</p>
      </div>
      <div class="aud reveal">
        <div class="aud__label">Tier 2</div>
        <h4>Co-build</h4>
        <p>Solutions Engineer dedicado para la integración. Co-marketing en cuentas compartidas. Revenue share negociable.</p>
      </div>
      <div class="aud reveal">
        <div class="aud__label">Tier 3</div>
        <h4>Strategic</h4>
        <p>Roadmap conjunto. Acceso a features pre-release. Branding co-marketing. Equipo de cuenta dedicado.</p>
      </div>
      <div class="aud reveal">
        <div class="aud__label">Tier 0</div>
        <h4>Affiliate</h4>
        <p>Link de referido con tracking. Sin integración técnica. Comisión por reserva generada.</p>
      </div>
    </div>
  </div>
</section>

<!-- FAQ -->
<section class="sec">
  <div class="sec__inner">
    <div class="sec__head reveal">
      <div class="sec__eyebrow">Preguntas frecuentes</div>
      <h2 class="sec__title">FAQ para equipos de producto y tech.</h2>
    </div>
    <div class="faq__list">
      <div class="faq__item reveal"><button class="faq__q"><span>¿Hay sandbox para hacer QA sin afectar producción?</span><span>+</span></button><div class="faq__a">Sí. Sandbox con datos sintéticos disponible desde el día 1. Endpoint base separado, credenciales de prueba, datos reseteables. No consume cuota de producción.</div></div>
      <div class="faq__item reveal"><button class="faq__q"><span>¿Qué SDKs ofrecen?</span><span>+</span></button><div class="faq__a">SDK oficial en JavaScript (Node + browser) y Python. Comunidad mantiene wrappers en Go, PHP y Ruby. API REST documentada en OpenAPI 3.0 para generar cliente en cualquier lenguaje.</div></div>
      <div class="faq__item reveal"><button class="faq__q"><span>¿Cómo se autentica la API?</span><span>+</span></button><div class="faq__a">OAuth 2.0 client credentials para integraciones server-to-server. API keys con scopes para integraciones rápidas. JWT con refresh para sesiones de usuario final si embebés UI.</div></div>
      <div class="faq__item reveal"><button class="faq__q"><span>¿Hay rate limits?</span><span>+</span></button><div class="faq__a">100 req/sec por defecto, escalable según plan. Headers con quota disponible y reset time en cada response. Webhook delivery con retry exponencial automático.</div></div>
      <div class="faq__item reveal"><button class="faq__q"><span>¿Soporte para devs?</span><span>+</span></button><div class="faq__a">Canal de Slack compartido para partners Tier 2+. Email a partners@roombeast.com con SLA de 24h. Office hours mensuales con nuestro equipo de tech.</div></div>
    </div>
  </div>
</section>

<!-- FINAL CTA -->
<section class="final" id="partners">
  <div class="final__inner reveal">
    <h2>¿Construyendo travel-tech? Hablemos.</h2>
    <p>30 minutos con un Solutions Engineer para entender qué necesitás y armar el path de integración.</p>
    <div class="hero__ctas">
      <a href="mailto:partners@roombeast.com?subject=API%20Partner%20RoomBeast" class="btn btn--primary btn--lg">Solicitar acceso API</a>
      <a href="./index.html#demo" class="btn btn--outline btn--lg">Hablar con ventas</a>
    </div>
  </div>
</section>
'''

# Write pages
pages = {
    'soy-agencia.html': page(
        'RoomBeast para agencias — Plataforma B2B de reservas hoteleras',
        'Reemplaza Excel y mail por una plataforma de reservas moderna. 12,000+ hoteles, margen configurable, dashboards y API.',
        agencia_body
    ),
    'soy-hotel.html': page(
        'RoomBeast para hoteles — Venta B2B en LATAM sin costo ni comisiones',
        'Sumá tu hotel a la red B2B más grande de LATAM. Sin doble entrada de inventario. Pagos a 30 días. Sin setup fee.',
        hotel_body
    ),
    'soy-empresa.html': page(
        'RoomBeast para empresas — tecnología corporate con tu política codificada',
        'Tu política de viajes ejecutable en una plataforma. Tarifas mayoristas, autorización por flujo y acceso sin costo al marketplace.',
        empresa_body
    ),
    'integraciones.html': page(
        'RoomBeast API — Integraciones para partners de travel-tech',
        'Conectá tu producto a la red B2B hotelera más grande de LATAM. API REST, webhooks, sandbox, SDKs JS/Python.',
        integraciones_body
    ),
}

for fname, content in pages.items():
    fp = os.path.join(os.path.dirname(__file__), fname)
    with open(fp, 'w') as f:
        f.write(content)
    print(f"OK: {fname} ({len(content)} chars)")
