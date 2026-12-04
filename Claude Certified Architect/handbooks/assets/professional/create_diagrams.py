"""Create original, localised handbook diagrams; requires Pillow.

These are new vector-like diagrams, not edits to the existing study cards.
Reference palette: study-diagrams/full-course/STYLE-GUIDE.md.
"""
from pathlib import Path
import math
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
FONT = Path('/System/Library/Fonts/Supplemental/Arial.ttf')
BOLD = Path('/System/Library/Fonts/Supplemental/Arial Bold.ttf')
INK = '#292723'
PAPER = '#FAF7F2'
TERRA = '#C96F50'
PEACH = '#F1DDD2'
SAGE = '#77836A'
BLUE = '#68818D'
OCHRE = '#B58A3C'

# Each locale has the same diagrams, panel meanings, flow and example.
DATA = [
('01-discovery', {
'en': ('FROM NEED TO EVIDENCE', 'Discovery before architecture',
 [('Listen', 'Observe the current work. Ask what success means, which errors matter and which constraints cannot be traded away.'),
  ('Translate', 'Turn statements into requirements. Specify scope, outcome, population, threshold, measurement and owner.'),
  ('Document', 'Compare feasible options. Record evidence, assumptions, rejected alternatives and a condition for revisiting the decision.')],
 ['Business need', 'Acceptance criteria', 'Design decision', 'Evidence'],
 'WORKED EXAMPLE', 'Northstar drafts support replies. Tenant isolation is mandatory. Autonomous refunds are out of scope. A prototype tests quality and review demand before wider rollout.',
 'REMEMBER: A convincing demo is evidence for a next step, not proof of production readiness.'),
'it': ('DAL BISOGNO ALLE EVIDENZE', 'Discovery prima dell’architettura',
 [('Ascoltare', 'Osserva il lavoro attuale. Chiedi cosa significa successo, quali errori contano e quali vincoli sono inderogabili.'),
  ('Tradurre', 'Trasforma le affermazioni in requisiti. Specifica ambito, esito, popolazione, soglia, misura e responsabile.'),
  ('Documentare', 'Confronta opzioni fattibili. Registra evidenze, ipotesi, alternative scartate e condizioni per riesaminare la scelta.')],
 ['Bisogno di business', 'Criteri di accettazione', 'Scelta progettuale', 'Evidenze'],
 'ESEMPIO SVOLTO', 'Northstar prepara risposte. L’isolamento dei tenant è obbligatorio. I rimborsi autonomi sono esclusi. Il prototipo misura qualità e domanda di revisione prima di estendere.',
 'DA RICORDARE: Una demo convincente sostiene il passo successivo, non prova la prontezza operativa.')
}),
('02-integration', {
'en': ('INTEGRATE ACROSS EXPLICIT BOUNDARIES', 'Choose the mechanism; preserve authority',
 [('API or CLI', 'Use a defined operation or an approved program. Specify identity, inputs, errors, side effects and execution limits.'),
  ('MCP', 'Expose capabilities through a common interface. Discovery helps selection; the execution service still enforces access.'),
  ('Agent delegation', 'Delegate a task with its own lifecycle. Define scope, evidence, budget, cancellation and incomplete outcomes.')],
 ['Verified identity', 'Authorise resource', 'Validate action', 'Execute and trace'],
 'NORTHSTAR BOUNDARY', 'A model may propose an order reference. The backend derives the tenant and checks ownership. A valid service credential does not grant every user access to every order.',
 'REMEMBER: Loading a tool definition does not grant permission; hiding it does not revoke permission.'),
'it': ('INTEGRARE CON CONFINI ESPLICITI', 'Scegli il meccanismo e conserva i limiti di autorità',
 [('API o CLI', 'Usa un’operazione definita o un programma approvato. Specifica identità, input, errori, effetti e limiti di esecuzione.'),
  ('MCP', 'Esponi capacità con un’interfaccia comune. La discovery aiuta la scelta; il servizio impone comunque gli accessi.'),
  ('Delega ad agenti', 'Delega un compito con un proprio ciclo di vita. Definisci ambito, evidenze, budget, annullamento ed esiti incompleti.')],
 ['Identità verificata', 'Autorizza risorsa', 'Valida azione', 'Esegui e traccia'],
 'CONFINE NORTHSTAR', 'Il modello può proporre il riferimento di un ordine. Il backend ricava il tenant e verifica la proprietà. Una credenziale valida non concede a ogni utente tutti gli ordini.',
 'DA RICORDARE: Caricare una definizione non concede permessi; nasconderla non li revoca.')
}),
('03-experiments', {
'en': ('VALIDATE THE CHANGE YOU WILL RELEASE', 'Different stages answer different questions',
 [('Offline evaluation', 'Use representative and adversarial cases. Grade outcome and trajectory. Mandatory safety and security failures block release.'),
  ('Shadow testing', 'Run the candidate without user impact or side effects. Score its outputs. You cannot measure reactions to an unseen answer.'),
  ('Controlled rollout', 'A canary checks limited live exposure. An A/B test estimates an effect with planned assignment, metrics and stopping rules.')],
 ['Versioned candidate', 'Required gates', 'Bounded exposure', 'Review decision'],
 'SIMULATED A/B RESULT', 'A: 800/1,000 accepted. B: 830/1,000. The observed gain is 3 percentage points. An approximate independent-case 95% interval includes zero. Account for customer clustering.',
 'REMEMBER: Better aggregate quality does not compensate for a failed mandatory security gate.'),
'it': ('VALIDARE LA MODIFICA DA RILASCIARE', 'Fasi diverse rispondono a domande diverse',
 [('Evaluation offline', 'Usa casi rappresentativi e avversariali. Valuta esito e traiettoria. Errori bloccanti di safety e security impediscono il rilascio.'),
  ('Shadow Test', 'Esegui il candidato senza effetti o impatto sugli utenti. Valuta gli output. Non misuri reazioni a una risposta mai mostrata.'),
  ('Rollout controllato', 'Il Canary verifica un’esposizione live limitata. L’A/B stima un effetto con assegnazione, metriche e arresto pianificati.')],
 ['Candidato versionato', 'Gate obbligatori', 'Esposizione limitata', 'Decisione motivata'],
 'RISULTATO A/B SIMULATO', 'A: 800/1.000 accettati. B: 830/1.000. Il guadagno osservato è 3 punti. L’intervallo approssimato al 95% per casi indipendenti include zero. Considera il clustering per cliente.',
 'DA RICORDARE: La qualità media migliore non compensa un gate obbligatorio di sicurezza fallito.')
}),
('04-safety', {
'en': ('PROTECT INPUTS, OUTPUTS AND ACTIONS', 'Controls need an owner and a defined failure response',
 [('Input boundary', 'Screen user input and untrusted retrieved content. A document can carry indirect injection after the initial user check.'),
  ('Output boundary', 'Check the answer before returning it. Filtering cannot undo data already disclosed to a processor or an action already executed.'),
  ('Action boundary', 'Before execution, enforce identity, resource scope, business state and exact approval. Block when mandatory checks are unavailable.')],
 ['Untrusted request', 'Controlled processing', 'Authorised action', 'Reviewed outcome'],
 'EXACT APPROVAL', 'Bind approval to the principal, order, recipient, amount, currency and policy where applicable. A changed action needs revalidation. Give reviewers evidence and realistic capacity.',
 'REMEMBER: A model prompt guides behaviour; server-side controls enforce the authority boundary.'),
'it': ('PROTEGGERE INPUT, OUTPUT E AZIONI', 'Ogni controllo richiede un responsabile e una risposta al guasto',
 [('Confine di input', 'Esamina input e contenuti recuperati non attendibili. Un documento può veicolare injection indiretta dopo il primo controllo.'),
  ('Confine di output', 'Verifica prima di rispondere. Il filtro non annulla dati già trasmessi a un fornitore o azioni già eseguite.'),
  ('Confine di azione', 'Prima di eseguire, imponi identità, ambito, stato e approvazione esatta. Blocca se mancano controlli obbligatori.')],
 ['Richiesta non fidata', 'Elaborazione protetta', 'Azione autorizzata', 'Esito verificato'],
 'APPROVAZIONE ESATTA', 'Associa l’approvazione a identità, ordine, destinatario, importo, valuta e policy dove rilevanti. Se l’azione cambia, rivalida. Dai ai revisori evidenze e capacità realistica.',
 'DA RICORDARE: Il prompt guida il comportamento; i controlli server impongono il confine di autorità.')
}),
('05-lifecycle', {
'en': ('MAKE THE SYSTEM SAFE TO INHERIT', 'A handoff is an operational capability',
 [('Preserve rationale', 'Record decisions, evidence, rejected options and review triggers. Keep architecture, identity and data flows current.'),
  ('Demonstrate recovery', 'Walk through outages, unknown write status and rollback. State what operators can do and when escalation is mandatory.'),
  ('Enable the team', 'Share instructions and versioned procedures. Verify effective controls. Pilot real workflows and measure accepted work, quality and cost.')],
 ['Signal', 'Triage and decision', 'Controlled change', 'Review evidence'],
 'NORTHSTAR HANDOFF', 'Provide ADRs, evaluation gates, version inventory, dashboards, runbooks, owners and rollback conditions. Rehearse a dependency outage with the receiving team.',
 'REMEMBER: A dashboard shows a signal; an owned feedback loop turns it into a reviewed action.'),
'it': ('RENDERE IL SISTEMA TRASFERIBILE', 'Il passaggio di consegne è una capacità operativa',
 [('Conservare ragioni', 'Registra scelte, evidenze, alternative e trigger di riesame. Aggiorna architettura e flussi di identità e dati.'),
  ('Provare il recupero', 'Simula guasti, scritture con stato sconosciuto e rollback. Definisci azioni consentite ed escalation obbligatorie.'),
  ('Preparare il team', 'Condividi istruzioni e procedure versionate. Verifica i controlli. Prova workflow reali e misura lavoro accettato, qualità e costo.')],
 ['Segnale', 'Triage e decisione', 'Modifica controllata', 'Riesame evidenze'],
 'HANDOFF NORTHSTAR', 'Consegna ADR, gate, inventario versioni, dashboard, runbook, responsabili e condizioni di rollback. Prova un guasto di dipendenza con il team ricevente.',
 'DA RICORDARE: La dashboard mostra un segnale; un feedback loop con responsabili lo traduce in azione verificata.')
})]


def font(size, bold=False):
    return ImageFont.truetype(str(BOLD if bold else FONT), size)


def wrap(draw, text, face, width):
    lines, line = [], ''
    for word in text.split():
        candidate = (line + ' ' + word).strip()
        if draw.textlength(candidate, font=face) > width and line:
            lines.append(line)
            line = word
        else:
            line = candidate
    if line:
        lines.append(line)
    return lines


def textblock(draw, text, xy, width, size=30, bold=False, fill=INK, max_bottom=None):
    face = font(size, bold)
    x, y = xy
    for line in wrap(draw, text, face, width):
        if max_bottom is not None and y + size > max_bottom:
            raise ValueError(f'Text would overflow: {text}')
        draw.text((x, y), line, font=face, fill=fill)
        y += int(size * 1.30)
    return y


def arrow(draw, start, end):
    draw.line([start, end], fill=INK, width=4)
    x, y = end
    draw.polygon([(x,y),(x-15,y-9),(x-15,y+9)], fill=INK)


def icon(draw, kind, x, y, color):
    # Small original line drawings, separate from the text area.
    if kind == 0:
        draw.rounded_rectangle((x,y,x+62,y+76),radius=6,fill='#FFFFFF',outline=INK,width=3)
        for yy in (y+20,y+35,y+50):
            draw.line((x+12,yy,x+49,yy),fill=color,width=5)
    elif kind == 1:
        draw.polygon([(x+32,y),(x+65,y+13),(x+61,y+48),(x+32,y+75),(x+3,y+48),(x,y+13)],fill='#E2E9DF',outline=INK,width=3)
        draw.line([(x+17,y+35),(x+29,y+47),(x+49,y+23)],fill=color,width=6)
    else:
        draw.ellipse((x+18,y,x+48,y+30),fill='#F1DDD2',outline=INK,width=3)
        draw.rounded_rectangle((x+5,y+37,x+61,y+76),radius=13,fill='#DCE7EA',outline=INK,width=3)


def render(name, locale, data, number):
    title, sub, panels, flow, label, example, remember = data
    im = Image.new('RGB',(1800,1150),PAPER)
    draw = ImageDraw.Draw(im)
    draw.rounded_rectangle((20,18,1780,95),radius=21,fill=TERRA)
    draw.text((45,36),'CLAUDE CERTIFIED ARCHITECT | PROFESSIONAL',font=font(34,True),fill='white')
    draw.text((1640,36),f'{number:02d}/05',font=font(34,True),fill='white')
    draw.rounded_rectangle((20,112,1780,192),radius=17,fill=PEACH)
    # Titles must remain on one line at this deliberately legible size.
    title_size=44
    while draw.textlength(title,font=font(title_size,True)) > 1680:
        title_size-=1
    draw.text((45,126),title,font=font(title_size,True),fill=INK)
    draw.text((45,207),sub,font=font(29),fill=INK)
    for n,(heading,body) in enumerate(panels):
        x=25+n*590
        color=[TERRA,SAGE,BLUE][n]
        draw.rounded_rectangle((x,260,x+570,660),radius=20,outline=INK,width=3,fill=['#FCF3EE','#F0F3EA','#EEF2F4'][n])
        draw.ellipse((x+20,280,x+77,337),fill=color)
        draw.text((x+39,287),str(n+1),font=font(34,True),fill='white')
        textblock(draw,heading,(x+94,288),445,size=31,bold=True,max_bottom=365)
        icon(draw,n,x+465,552,color)
        textblock(draw,body,(x+23,385),522,size=31,max_bottom=540)
    y=701
    for n,text in enumerate(flow):
        x=25+n*445
        draw.rounded_rectangle((x,y,x+415,y+125),radius=16,fill='#E8ECDD',outline=INK,width=3)
        lines=wrap(draw,text,font(29,True),375)
        yy=y+(125-len(lines)*38)//2-3
        for line in lines:
            w=draw.textlength(line,font=font(29,True))
            draw.text((x+(415-w)/2,yy),line,font=font(29,True),fill=INK)
            yy+=38
        if n<3:
            arrow(draw,(x+419,y+62),(x+440,y+62))
    draw.rounded_rectangle((25,860,1775,1040),radius=18,outline=INK,width=3,fill='#F1DDD2')
    draw.text((48,879),label,font=font(29,True),fill=INK)
    textblock(draw,example,(48,929),1690,size=29,max_bottom=1029)
    draw.rounded_rectangle((25,1060,1775,1130),radius=14,fill=SAGE)
    textblock(draw,remember,(45,1081),1710,size=24,bold=True,fill='white',max_bottom=1128)
    folder=HERE/locale
    folder.mkdir(exist_ok=True)
    im.save(folder/f'{name}.png', optimize=True)


if __name__ == '__main__':
    for i,(name,locales) in enumerate(DATA,1):
        for locale,data in locales.items():
            render(name,locale,data,i)
    print('Created 10 localised diagrams at 1800 x 1150 pixels.')
