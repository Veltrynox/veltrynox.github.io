---
layout: default
title: Ivan Larinin | Tools & Technical Artist (Unreal C++)
description: Tools & Technical Artist. Unreal Engine C++ tools, shaders and procedural systems. Film VFX at DNEG on Dune (Part One) and Dune: Part Three, shipped VR game on the Meta Quest Store.
---

<!-- Hero: who I am in one screen -->
<section class="hero">
  <div class="hero-badge">📍 Montreal · Open to Technical Artist &amp; Tools roles</div>
  <h1 class="hero-title">
    <span class="hero-title-gradient">Tools &amp; Technical Artist</span>
  </h1>
  <p class="hero-subtitle">
    <strong style="color: var(--text-primary); font-size: 1.25rem; display: block; margin-bottom: 0.5rem;">Unreal C++ tools, shaders and procedural systems.</strong>
    Film VFX at DNEG on <em>Dune (Part One)</em> and <em>Dune: Part Three</em>, plus my own Unreal Engine tools and shipped games.
  </p>

  <ul class="proof-strip">
    <li><span class="proof-label">Film VFX · DNEG</span><em>Dune (Part One)</em> 2019–2021 · <em>Dune: Part Three</em> 2025–2026</li>
    <li><span class="proof-label">Shipped solo</span>Carve-o-Lantern (Meta Quest Store, UE5 C++) and Star Bazaar (Godot)</li>
    <li><span class="proof-label">Unreal tools</span>Quest System plugin with a Slate graph editor</li>
  </ul>

  <div class="hero-links">
    <a href="{{ '/assets/Ivan_Larinin_Resume.pdf' | relative_url }}" download="Ivan_Larinin_Resume.pdf" class="btn btn-primary">📄 Resume (PDF)</a>
    <a href="mailto:ilarin75@gmail.com" class="btn btn-secondary">✉️ Email</a>
    <a href="https://www.linkedin.com/in/ivan-larinin-7b935367/" target="_blank" rel="noopener" class="btn btn-secondary">💼 LinkedIn</a>
    <a href="https://github.com/Veltrynox" target="_blank" rel="noopener" class="btn btn-secondary">📂 GitHub</a>
  </div>
</section>

<!-- SECTION 1: Film VFX credit -->
<section id="film" style="margin-bottom: 4.5rem;">

  <div class="section-header">
    <h2 class="section-title">
      <span class="section-title-icon">🎬</span> Film VFX
    </h2>
  </div>

  <ul class="film-credits">
    <li><em>Dune (Part One)</em> · DNEG<span>2019–2021</span></li>
    <li><em>Dune: Part Three</em> · DNEG<span>2025–2026</span></li>
  </ul>

  <div class="card featured-card">
    <div class="card-body featured-grid">
      <div>
        <div class="card-media-badge">DNEG · DUNE (PART ONE) · 2019–2021</div>
        <h3 class="card-title" style="font-size: 1.6rem; margin-top: 0.5rem;">Sand Dune Simulation Tool</h3>
        <p class="card-role"><strong>My role:</strong> designed and wrote the solver, a native C++ node with an OpenCL version.</p>
        <p class="card-description">
          Custom simulation node for sand dune dynamics on the feature film <em>Dune (Part One)</em> at DNEG. Instead of a heavy grain solver, it moves sand with a cellular-automata mass transfer algorithm, which keeps large landscapes fast to simulate.
        </p>
        <div class="card-tags">
          <span class="tag tag-cpp">C++</span>
          <span class="tag tag-shader">OpenCL</span>
          <span class="tag">Film VFX</span>
        </div>
        <div class="card-footer" style="padding-top: 1rem;">
          <a href="sandpile.html" class="btn btn-primary btn-sm">📝 Technical Breakdown</a>
          <a href="https://github.com/Veltrynox/misc_samples/tree/main/OpenCL/sandpile_algorithm" target="_blank" rel="noopener" class="btn btn-secondary btn-sm">📂 Source</a>
        </div>
      </div>
      <div class="card-media" style="border-radius: var(--radius-md); box-shadow: 0 8px 25px rgba(0,0,0,0.4);">
        <img src="https://github.com/user-attachments/assets/b90e06e2-ef6f-41de-aba2-c4a26697257a" alt="Sand dune simulation" loading="lazy">
      </div>
    </div>
  </div>

</section>

<!-- SECTION 2: Shipped Games -->
<section id="games" style="margin-bottom: 4.5rem;">

  <div class="section-header">
    <h2 class="section-title">
      <span class="section-title-icon">🎮</span> Shipped Games
    </h2>
  </div>

  <div class="grid" style="margin-bottom: 0;">

    <!-- Carve-o-Lantern (Meta Quest VR) -->
    <div class="card">
      <a href="pumpkincarve.html" class="card-media" style="display: block;">
        <span class="card-media-badge">META QUEST STORE</span>
        <img src="{{ '/assets/media/pumpkin_carve_cover.jpg' | relative_url }}" alt="Carve-o-Lantern VR pumpkin carving game" loading="lazy">
      </a>
      <div class="card-body">
        <h3 class="card-title"><a href="pumpkincarve.html" style="color: inherit; text-decoration: none;">Carve-o-Lantern</a></h3>
        <p class="card-role"><strong>My role:</strong> solo, from first prototype to store release.</p>
        <p class="card-description">
          VR pumpkin carving game in Unreal Engine 5 C++. The pumpkin is a signed distance field carved with 25 tools and remeshed asynchronously; a 150k-triangle pumpkin rebuilds in 17–29 ms on Quest.
        </p>
        <div class="card-tags">
          <span class="tag tag-cpp">Unreal Engine 5</span>
          <span class="tag tag-shader">SDF</span>
          <span class="tag tag-unity">Meta Quest</span>
        </div>
        <div class="card-footer">
          <a href="https://www.meta.com/experiences/carve-o-lantern/1497913296735641/" target="_blank" rel="noopener" class="btn btn-primary btn-sm">🛒 Meta Store</a>
          <a href="pumpkincarve.html" class="btn btn-secondary btn-sm">📝 Breakdown</a>
        </div>
      </div>
    </div>

    <!-- Star Bazaar (Browser, Godot) -->
    <div class="card">
      <a href="https://star-bazaar-beta.vercel.app" target="_blank" rel="noopener" class="card-media" style="display: block;">
        <span class="card-media-badge">PLAY IN BROWSER</span>
        <img src="{{ '/assets/media/star_bazaar_cover.jpg' | relative_url }}" alt="Star Bazaar space station orbiting a distant star" loading="lazy">
      </a>
      <div class="card-body">
        <h3 class="card-title"><a href="https://star-bazaar-beta.vercel.app" target="_blank" rel="noopener" style="color: inherit; text-decoration: none;">Star Bazaar</a></h3>
        <p class="card-role"><strong>My role:</strong> solo: design, code and release.</p>
        <p class="card-description">
          Single-player space trading strategy game made in Godot 4. You run a trading company: ships fly automated routes, you decide where to invest, grow your worlds and raise the Star Bazaar stage by stage before the term ends.
        </p>
        <div class="card-tags">
          <span class="tag tag-cpp">Godot 4</span>
          <span class="tag tag-shader">GDScript</span>
          <span class="tag tag-unity">Web</span>
        </div>
        <div class="card-footer">
          <a href="https://star-bazaar-beta.vercel.app" target="_blank" rel="noopener" class="btn btn-primary btn-sm">▶ Play Now</a>
          <a href="https://github.com/Veltrynox/star-bazaar" target="_blank" rel="noopener" class="btn btn-secondary btn-sm">📂 Source</a>
        </div>
      </div>
    </div>

  </div>

</section>

<!-- SECTION 3: Unreal Engine Tools -->
<section id="tools" style="margin-bottom: 4.5rem;">

  <div class="section-header">
    <h2 class="section-title">
      <span class="section-title-icon">🛠️</span> Unreal Engine Tools
    </h2>
  </div>

  <div class="card featured-card">
    <div class="card-body featured-grid">
      <div>
        <div class="card-media-badge">UE5 C++ PLUGIN</div>
        <h3 class="card-title" style="font-size: 1.6rem; margin-top: 0.5rem;">Quest System Plugin</h3>
        <p class="card-role"><strong>My role:</strong> built from scratch: runtime module, editor module and graph UI.</p>
        <p class="card-description">
          Designers build quests as a visual node graph inside the Unreal editor (custom Slate graph editor). At runtime a world subsystem runs the graph as a multi-root DAG and saves quest state to JSON.
        </p>
        <div class="card-tags">
          <span class="tag tag-cpp">Unreal Engine 5</span>
          <span class="tag tag-csharp" style="color: #38bdf8; border-color: rgba(56, 189, 248, 0.3);">C++</span>
          <span class="tag tag-unity">Slate UI</span>
          <span class="tag">Editor Tools</span>
        </div>
        <div class="card-footer" style="padding-top: 1rem;">
          <a href="questsystem.html" class="btn btn-primary btn-sm">📝 Technical Breakdown</a>
          <a href="https://github.com/Veltrynox/UE5-QuestSystem" target="_blank" rel="noopener" class="btn btn-secondary btn-sm">📂 GitHub</a>
        </div>
      </div>
      <div class="card-media" style="border-radius: var(--radius-md); box-shadow: 0 8px 25px rgba(0,0,0,0.4);">
        <img src="{{ '/assets/media/quest_system_graph.png' | relative_url }}" alt="Unreal Engine 5 Quest System graph editor" loading="lazy">
      </div>
    </div>
  </div>

</section>

<!-- SECTION 4: Shaders & Real-Time Graphics -->
<section id="graphics" style="margin-bottom: 4.5rem;">

  <div class="section-header">
    <h2 class="section-title">
      <span class="section-title-icon">🌊</span> Shaders &amp; Real-Time Graphics
    </h2>
  </div>

  <div class="grid" style="margin-bottom: 0;">

    <!-- Ocean Shader -->
    <div class="card">
      <div class="card-media">
        <span class="card-media-badge">COMPUTE SHADER</span>
        <img src="https://github.com/user-attachments/assets/158e0db6-c761-473b-b1be-e137b3e6992d" alt="Ocean shader preview" loading="lazy">
      </div>
      <div class="card-body">
        <h3 class="card-title">Ocean Shader (Gerstner Waves)</h3>
        <p class="card-description">
          Moved the Gerstner wave math from the vertex shader to a compute shader, so simulation cost no longer depends on mesh density. Outputs global displacement and normal maps, with distance-based tessellation and an underwater split view.
        </p>
        <div class="card-tags">
          <span class="tag tag-shader">Compute Shader</span>
          <span class="tag tag-shader">HLSL</span>
          <span class="tag">Tessellation</span>
        </div>
        <div class="card-footer">
          <a href="oceanshader.html" class="btn btn-primary btn-sm">📝 Read Article</a>
        </div>
      </div>
    </div>

    <!-- Caustics Projector Shader -->
    <div class="card">
      <div class="card-media">
        <span class="card-media-badge">PROJECTOR SHADER</span>
        <img src="{{ '/assets/media/caustic_shader.gif' | relative_url }}" alt="Caustics projector shader" loading="lazy">
      </div>
      <div class="card-body">
        <h3 class="card-title">Caustics Projector Shader (URP)</h3>
        <p class="card-description">
          Underwater caustics projected onto any geometry using depth reconstruction, box-bounds clipping, wave normal distortion and chromatic aberration.
        </p>
        <div class="card-tags">
          <span class="tag tag-shader">HLSL</span>
          <span class="tag tag-unity">Unity URP</span>
          <span class="tag">Projector Shader</span>
        </div>
        <div class="card-footer">
          <a href="caustics.html" class="btn btn-primary btn-sm">📝 Read Article</a>
        </div>
      </div>
    </div>

    <!-- Scatter Brush Editor Tool -->
    <div class="card">
      <div class="card-media">
        <span class="card-media-badge">EDITOR TOOL</span>
        <img src="{{ '/assets/media/scattering_unity.gif' | relative_url }}" alt="Scatter brush tool demonstration" loading="lazy">
      </div>
      <div class="card-body">
        <h3 class="card-title">Scatter Brush Editor Tool</h3>
        <p class="card-description">
          Artist tool for painting prefabs directly onto terrain in the Scene View, with surface normal alignment, hotkeys and full Undo support.
        </p>
        <div class="card-tags">
          <span class="tag tag-unity">Unity</span>
          <span class="tag tag-csharp">C#</span>
          <span class="tag">Editor Tools</span>
        </div>
        <div class="card-footer">
          <a href="unityscatter.html" class="btn btn-primary btn-sm">📝 Read Article</a>
        </div>
      </div>
    </div>

  </div>

  <p class="more-link"><a href="blog.html">More technical write-ups in the blog →</a></p>

</section>

<!-- Skills -->
<section id="skills" style="margin-bottom: 2rem;">
  <div class="section-header">
    <h2 class="section-title">
      <span class="section-title-icon">⚙️</span> Skills
    </h2>
  </div>
  <ul class="skills-list">
    <li><strong>Unreal Engine 5:</strong> C++, Slate, Blueprint, Subsystems, editor plugins</li>
    <li><strong>Graphics:</strong> HLSL, compute shaders, SDFs, GPU instancing, tessellation</li>
    <li><strong>Also:</strong> Unity (C#), Godot, Python, OpenCL, Houdini, web-based tools (JS/HTML)</li>
  </ul>
</section>

<!-- Contact -->
<section id="contact" class="contact-section">
  <div class="contact-card">
    <h2>Let's talk</h2>
    <p>I'm looking for Technical Artist and Tools Programmer roles in games, film VFX and virtual production. Based in Montreal, open to on-site, hybrid or remote.</p>
    <div class="hero-links">
      <a href="mailto:ilarin75@gmail.com" class="btn btn-primary">✉️ ilarin75@gmail.com</a>
      <a href="https://www.linkedin.com/in/ivan-larinin-7b935367/" target="_blank" rel="noopener" class="btn btn-secondary">💼 LinkedIn</a>
    </div>
  </div>
</section>
