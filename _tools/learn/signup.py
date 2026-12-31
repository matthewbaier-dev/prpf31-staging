"""The sign-up page (/sign-up/) and the community map (/community-map/). build.py calls these.

The form sends nothing anywhere until ENDPOINT holds the address of the Foundation's own script.
While it is empty the page runs as a preview: people can fill it in and nothing is sent or saved.
The map reads assets/community-map.json, which holds totals only. "sample": true shows the sample notice."""
import html, json, os

ENDPOINT = ""
HERE = os.path.dirname(__file__)
SHAPES = json.load(open(os.path.join(HERE, "..", "map", "shapes.json")))
LEVELS = [(5, "5 to 9"), (10, "10 to 24"), (25, "25 to 49"), (50, "50 or more")]
GROUP = "https://www.facebook.com/groups/prpf31"

esc = lambda s: html.escape(s, quote=True)

CONNECTIONS = [
    ("self-rp", "I have PRPF31 RP"),
    ("self-no-symptoms", "I have a PRPF31 change but no symptoms"),
    ("parent", "My child has a PRPF31 change"),
    ("family", "Another relative or my partner has a PRPF31 change"),
    ("waiting", "I have RP and am waiting for a genetic test or result"),
    ("friend", "I am a friend or supporter"),
    ("professional", "I am a clinician or researcher"),
]
CHOICES = [
    ("news", "Email me news about PRPF31 research, studies and trials.", "We write when there is something to share."),
    ("research", "Contact me about studies, trials and surveys I may want to take part in.", "We write to you and you decide. We don't give your name to researchers or companies."),
    ("map", "Count me in the community map and totals.", "The map shows totals only. It never shows names or towns."),
]


def options(names, first=()):
    top = "".join(f'<option value="{c}">{esc(names[c])}</option>' for c in first)
    rest = "".join(f'<option value="{c}">{esc(n)}</option>' for c, n in names.items() if c not in first)
    return (f'{top}<option disabled>──────────</option>' if first else "") + rest


def signup_body():
    radios = "".join(
        f'<label class="pick"><input type="radio" name="connection" value="{v}"{" required" if i == 0 else ""}><span>{esc(t)}</span></label>'
        for i, (v, t) in enumerate(CONNECTIONS))
    checks = "".join(
        f'<label class="pick"><input type="checkbox" name="{v}" value="yes" aria-describedby="hint-{v}"><span>{esc(t)}<small id="hint-{v}">{esc(h)}</small></span></label>'
        for v, t, h in CHOICES)
    return f'''
<div class="wrap lp-main">
  <article class="guide">
    <h2 id="what-signing-up-does">What Signing Up Does</h2>
    <ul>
      <li>We can tell you when a PRPF31 study or trial opens. None of the PRPF31 studies listed on our <a href="/clinical-trials/">Clinical Trials</a> page is openly recruiting at the moment.</li>
      <li>You are counted on our <a href="/community-map/">community map</a>, which shows researchers and companies how many of us there are and where we live.</li>
      <li>You choose what we may contact you about and can change your mind at any time.</li>
    </ul>
    <p>This is separate from <a href="{GROUP}" target="_blank" rel="noopener">our private Facebook group<span class="vh"> (opens in a new tab)</span></a>, where people and families support each other. You are welcome to join both.</p>

    <section class="form-card" id="join" aria-labelledby="join-h">
      <h2 id="join-h">Sign Up</h2>
      <p class="preview-note" id="preview-note" hidden><strong>Preview.</strong> You can fill in this form to try it. Nothing you type is sent or saved.</p>
      <noscript><p class="preview-note">This form needs JavaScript. You can also sign up by emailing <a href="mailto:hello@prpf31.org">hello@prpf31.org</a>.</p></noscript>

      <form id="signup" class="big-form" novalidate data-endpoint="{esc(ENDPOINT)}">
        <div class="errors" id="errors" role="alert" tabindex="-1" hidden></div>

        <div class="field">
          <label for="email">Email address</label>
          <input id="email" name="email" type="email" autocomplete="email" inputmode="email" autocapitalize="none" spellcheck="false" required>
        </div>

        <div class="field">
          <label for="first-name">First name <span class="optional-tag">(optional)</span></label>
          <input id="first-name" name="firstName" type="text" autocomplete="given-name" maxlength="60">
        </div>

        <fieldset class="field" id="connection">
          <legend>Your connection to PRPF31</legend>
          {radios}
        </fieldset>

        <div class="field">
          <label for="country">Where do you live?</label>
          <p class="hint" id="country-hint">Choose your country or territory. In the US, we'll also ask for your state.</p>
          <select id="country" name="country" autocomplete="country" aria-describedby="country-hint" required>
            <option value="">Choose a country</option>
            {options(SHAPES["names"], ("US",))}
          </select>
        </div>

        <div class="field" id="state-field" hidden>
          <label for="state">Which US state?</label>
          <select id="state" name="state" autocomplete="address-level1">
            <option value="">Choose a state</option>
            {options(SHAPES["stateNames"])}
            <option value="none">I'd prefer not to say</option>
          </select>
        </div>

        <fieldset class="field" id="choices">
          <legend>What may we do?</legend>
          <p class="hint">Choose at least one.</p>
          {checks}
        </fieldset>

        <fieldset class="field" id="agree">
          <legend>Your agreement</legend>
          <label class="pick"><input type="checkbox" name="adult" value="yes" required><span>I am 18 or over.<small>Parents and guardians can sign up for a child.</small></span></label>
          <label class="pick"><input type="checkbox" name="consent" value="yes" required><span>I agree that the PRPF31 Foundation may keep and use what I enter here for the things I chose above. This includes health and genetic information, such as my connection to PRPF31. The <a href="/privacy.html" target="_blank">privacy page<span class="vh"> (opens in a new tab)</span></a> explains how.</span></label>
        </fieldset>

        <div class="trap" aria-hidden="true"><label for="website">Leave this empty</label><input id="website" name="website" type="text" tabindex="-1" autocomplete="off"></div>

        <button type="submit" class="btn btn-primary">Sign Up</button>
      </form>

      <div id="thanks" tabindex="-1" hidden>
        <h3>Please Check Your Email</h3>
        <p id="thanks-live">We've sent you a message from hello@prpf31.org. Open it and confirm your address to finish signing up.</p>
        <p id="thanks-preview" class="preview-note" hidden><strong>Preview.</strong> On the live site you would now get an email asking you to confirm your address. Nothing was sent or saved.</p>

        <form id="more" class="big-form" novalidate>
          <h3>A Few Optional Questions</h3>
          <p>The answers help us show researchers who we are as a group. You can skip any of them.</p>

          <fieldset class="field">
            <legend>Has a genetic test confirmed a PRPF31 change?</legend>
            <label class="pick"><input type="radio" name="tested" value="yes"><span>Yes</span></label>
            <label class="pick"><input type="radio" name="tested" value="waiting"><span>I'm waiting for a result</span></label>
            <label class="pick"><input type="radio" name="tested" value="uncertain"><span>The result was uncertain</span></label>
            <label class="pick"><input type="radio" name="tested" value="no"><span>No test yet</span></label>
          </fieldset>

          <div class="field">
            <label for="variant">The change on the report, if you know it</label>
            <p class="hint" id="variant-hint">It starts with c. (our page on <a href="/test-results/" target="_blank">test results<span class="vh"> (opens in a new tab)</span></a> shows where to look).</p>
            <input id="variant" name="variant" type="text" autocapitalize="none" autocorrect="off" spellcheck="false" maxlength="80" aria-describedby="variant-hint">
          </div>

          <div class="field">
            <label for="birth-year">Year of birth</label>
            <input id="birth-year" name="birthYear" type="text" inputmode="numeric" pattern="[0-9]{{4}}" maxlength="4" class="short">
          </div>

          <div class="field">
            <label for="relatives">How many people in your family have a PRPF31 change, as far as you know?</label>
            <p class="hint" id="relatives-hint">Count yourself if you have one.</p>
            <input id="relatives" name="relatives" type="text" inputmode="numeric" maxlength="3" class="short" aria-describedby="relatives-hint">
          </div>

          <fieldset class="field">
            <legend>Has anyone else in your family signed up here?</legend>
            <p class="hint">This helps us avoid counting a family twice.</p>
            <label class="pick"><input type="radio" name="familySignedUp" value="yes"><span>Yes</span></label>
            <label class="pick"><input type="radio" name="familySignedUp" value="no"><span>No</span></label>
            <label class="pick"><input type="radio" name="familySignedUp" value="unsure"><span>I'm not sure</span></label>
          </fieldset>

          <div class="btn-row">
            <button type="submit" class="btn btn-primary">Send Answers</button>
            <button type="button" class="btn btn-secondary" id="skip-more">Skip</button>
          </div>
        </form>

        <div id="finished" tabindex="-1" hidden>
          <h3>Thank You for Being Counted</h3>
          <p>If you have relatives with a PRPF31 change, they can sign up too. This is the link to send them: <strong>prpf31.org/sign-up</strong></p>
          <div class="btn-row">
            <a class="btn btn-primary" href="/community-map/">See the community map</a>
            <a class="btn btn-secondary" href="{GROUP}" target="_blank" rel="noopener">Join our private group<span class="vh"> (opens in a new tab)</span></a>
          </div>
        </div>
      </div>
    </section>
  </article>
</div>'''


def legend():
    items = "".join(f'<li><span class="swatch lvl{i + 1}"></span>{t}</li>' for i, (_, t) in enumerate(LEVELS))
    return f'<ul class="map-key" aria-label="What the colors mean"><li><span class="swatch"></span>Fewer than 5 or none</li>{items}</ul>'


def world_svg():
    p = "".join(f'<path data-c="{c}" d="{d}"/>' for c, d in SHAPES["world"].items())
    plain = "".join(f'<path d="{d}"/>' for d in SHAPES["plain"])
    dots = "".join(f'<circle data-c="{c}" cx="{x}" cy="{y}" r="6"/>' for c, (x, y) in SHAPES["dots"].items())
    return f'<svg class="map" id="map-world" viewBox="0 0 1000 474" role="img" aria-label="World map shaded by the number of sign-ups in each country. The table below has the same numbers.">{plain}{p}<g class="dots">{dots}</g></svg>'


def us_svg():
    p = "".join(f'<path data-c="{c}" d="{d}"/>' for c, d in SHAPES["states"].items())
    return f'<svg class="map" id="map-us" viewBox="0 0 975 610" role="img" aria-label="Map of the United States shaded by the number of sign-ups in each state. The table below has the same numbers.">{p}</svg>'


def map_body():
    names = json.dumps({"countries": SHAPES["names"], "states": SHAPES["stateNames"]}, ensure_ascii=False, separators=(",", ":"))
    return f'''
<div class="wrap lp-main">
  <article class="guide map-page">
    <p class="preview-note" id="sample-note" hidden><strong>Sample numbers.</strong> These figures are made up to show how the map will look. They will be replaced once people sign up.</p>
    <noscript><p class="preview-note">The map needs JavaScript to load its numbers.</p></noscript>
    <p class="map-total" id="map-total" hidden></p>

    <h2 id="world">Around the World</h2>
    <figure class="map-fig">
      <span class="sample-tag" hidden>Sample</span>
      {world_svg()}
      <p class="map-read" id="read-world" aria-hidden="true">Tap or point at a country to see its total.</p>
      {legend()}
    </figure>
    <div id="table-world"></div>

    <h2 id="united-states">In the United States</h2>
    <figure class="map-fig">
      <span class="sample-tag" hidden>Sample</span>
      {us_svg()}
      <p class="map-read" id="read-us" aria-hidden="true">Tap or point at a state to see its total.</p>
      {legend()}
    </figure>
    <div id="table-us"></div>

    <h2 id="how-the-map-works">How the Map Works</h2>
    <ul>
      <li>The map counts people and families living with PRPF31 who signed up and asked to be counted. Clinicians, researchers and supporters are not included.</li>
      <li>A country or state gets its own number once at least five people there have signed up. Smaller numbers are added together, so nobody can be picked out.</li>
      <li>There are no names, towns or pins on the map.</li>
      <li>To be taken off the map, email <a href="mailto:hello@prpf31.org">hello@prpf31.org</a>.</li>
    </ul>
    <p>The numbers show who has signed up here, so they don't show how common PRPF31 RP is in any country.</p>
    <p><a class="btn btn-primary" href="/sign-up/">Sign up and be counted</a></p>
    <p class="map-credit" id="map-date"></p>
    <p class="map-credit">Map outlines: Natural Earth and the US Census Bureau.</p>
  </article>
</div>
<script type="application/json" id="map-names">{names}</script>'''
