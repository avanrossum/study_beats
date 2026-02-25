#!/usr/bin/env python3
"""
Suno Prompt Generator — Experimental electronic music style cues
Generates diverse, weighted, non-repetitive prompts for Suno AI music generation.

Each run produces a unique combination. Designed for variety-seeking ADHD brains
who want fresh background tracks for creative work sessions.

Usage:
    python suno_prompt_generator.py          # single prompt
    python suno_prompt_generator.py 5        # generate 5 prompts
    python suno_prompt_generator.py 5 --md   # 5 prompts, markdown formatted
"""

import random
import sys
import hashlib
from datetime import datetime

# =============================================================================
# CATEGORY POOLS — Edit these to taste. The script picks from each category
# with controlled diversity so you don't get "alien alien alien glitch alien"
# =============================================================================

GENRE_CORE = [
    "glitch hop", "psychedelic bass", "IDM", "experimental electronic",
    "downtempo bass music", "sound design", "micro-edited", "glitchy",
    "experimental bass", "wonky", "future garage", "halftime",
    "liquid bass", "neuro bass", "deep dubstep", "intelligent dance music",
    "trip hop", "abstract hip hop", "broken beat", "leftfield bass",
    "bass music", "electronica", "art bass", "post-dubstep",
    "tribal bass", "organic electronic", "dark bass", "space bass",
]

TEMPO_FEEL = [
    "70 bpm", "75 bpm", "80 bpm", "85 bpm", "90 bpm", "95 bpm",
    "100 bpm", "105 bpm", "108 bpm", "110 bpm", "115 bpm", "120 bpm",
    "halftime", "double-time feel", "swing rhythm", "broken beat",
    "shuffled", "syncopated", "polyrhythmic", "laid-back groove",
    "head-nodding tempo", "slow burn", "driving pulse", "loose timing",
]

SOUND_DESIGN = [
    "granular synthesis", "morphing textures", "alien sound design",
    "psychoacoustic", "warped samples", "resampled layers",
    "spectral processing", "time-stretched textures", "formant shifting",
    "pitch-bent tones", "bitcrushed elements", "tape-saturated",
    "frequency modulation", "additive synthesis", "wavetable morphing",
    "convolution textures", "vocoded layers", "ring modulation",
    "comb-filtered tones", "phase-distorted", "microsound",
    "prepared instrument samples", "found sound collage",
    "field recording manipulation", "harmonic distortion",
    "stochastic synthesis", "feedback loops", "resonant filtering",
    "flanged textures", "chorus-drenched pads",
]

PERCUSSION = [
    "micro-edited drums", "glitchy percussion", "organic breakbeats",
    "tribal polyrhythms", "granular drum hits", "shuffled hi-hats",
    "crisp snares", "layered rhythms", "chopped breaks",
    "syncopated drums", "vinyl scratching", "foley percussion",
    "hand drums", "processed tabla", "metallic hits",
    "click-heavy transients", "ghost notes", "rim shots",
    "brush drums", "finger drumming", "stuttered beats",
    "sidechain-pumped kicks", "sub-rattling bass drums",
    "off-grid percussion", "pitched percussion", "tuned toms",
    "crispy hi-hats", "lo-fi drum machine", "surgical drum edits",
    "jazz-influenced drumming", "breakcore fragments",
]

BASS_TEXTURE = [
    "sub-bass", "deep bass", "liquid bass", "morphing basslines",
    "wobbly bass", "reese bass", "growling bass", "round sub",
    "distorted bass", "filtered bass sweeps", "plucked bass",
    "fm bass", "acid bassline", "rubber bass", "tearing bass",
    "sustained low end", "rolling bassline", "staccato bass hits",
    "detuned bass", "warm analog bass", "modular bass tones",
    "chest-rattling sub", "clean sub frequencies",
]

ATMOSPHERE_MOOD = [
    "otherworldly", "fractal", "deep space", "biomechanical",
    "lucid dream", "interdimensional", "mycelial", "sentient",
    "dark ambient undertones", "cinematic", "ethereal", "hypnotic",
    "meditative", "introspective", "nocturnal", "subterranean",
    "forest floor", "bioluminescent", "crystalline", "volcanic",
    "tidal", "stratospheric", "fungal", "primordial",
    "sacred geometry", "machine consciousness", "liminal space",
    "dissolved ego", "time-dilated", "fever dream",
    "post-apocalyptic calm", "underwater cathedral",
    "abandoned space station", "overgrown ruins",
]

PRODUCTION = [
    "pristine mixdown", "high fidelity", "wide stereo field",
    "surgical eq", "complex layering", "dynamic range",
    "studio quality", "audiophile", "analog warmth",
    "lo-fi textures", "tape hiss", "vinyl crackle",
    "crisp transients", "spacious reverb", "tight compression",
    "parallel processing", "mid-side imaging", "binaural",
    "dithered", "mastered loud", "headroom preserved",
    "vintage console warmth", "saturated harmonics",
]

MELODIC_HARMONIC = [
    "evolving pads", "atmospheric synths", "detuned chords",
    "minor key", "modal harmony", "dissonant intervals",
    "microtonal hints", "pentatonic fragments", "whole tone passages",
    "ambient drones", "plucked melodies", "bell-like tones",
    "glass harmonics", "muted keys", "reversed melodies",
    "arpeggiated sequences", "generative melodies", "slow chord movement",
    "suspended chords", "cluster voicings", "harmonic overtones",
    "pitch-shifted vocals", "ghostly vocal chops", "throat singing textures",
    "didgeridoo undertones", "sitar-like resonance", "kalimba tones",
]

STRUCTURAL = [
    "instrumental", "no vocals", "long-form", "building intensity",
    "ambient intro", "drop-heavy", "minimal arrangement",
    "dense layering", "call and response", "tension and release",
    "gradual evolution", "sudden shifts", "stripped back sections",
    "crescendo build", "deconstructed", "collage-style",
    "seamless transitions", "surprise elements", "loop-based",
]

# =============================================================================
# TRACK NAME GENERATION POOLS
# =============================================================================

TRACK_PREFIXES = ["Neuro", "Chrono", "Aero", "Syn", "Poly", "Cyber", "Bio", "Clysto", "Proto", "Omni", "Meta", "Geo", "Helio", "Iso", "Macro", "Micro", "Neo", "Ortho", "Para", "Quasi", "Retro", "Tele", "Xeno", "Astro", "Cryo", "Ecto", "Endo", "Exo", "Holo", "Hydro", "Hyper", "Kino", "Litho", "Magneto", "Mechano", "Morphic", "Nano", "Pneumo", "Pseuda", "Pyro", "Sonico", "Stereo", "Techno", "Thermo", "Tribo", "Zeno", "Alu", "Chroma", "Dyna", "Epi", "Gyro", "Hemi", "Kilo", "Logo", "Mega", "Oligo", "Penta", "Tetra", "Uni"]
TRACK_SUFFIXES = ["genesis", "sphere", "lith", "tron", "morph", "plasm", "flux", "tech", "mancer", "naut", "scope", "stat", "tropic", "verse", "vore", "zoic", "phage", "pod", "clasm", "gon", "hedron", "bion", "byte", "cast", "chord", "code", "craft", "cyte", "drome", "form", "fuge", "glitch", "gram", "graph", "kinesis", "logy", "metric", "nomy", "pathy", "phony", "port", "pulse", "scape", "sequence", "shift", "sonic", "sync", "taxis", "ton", "tronics", "type", "wave", "zoa", "arch", "crat", "dox", "latry"]
TRACK_ADJECTIVES = ["Crystalline", "Subterranean", "Bioluminescent", "Fractal", "Liminal", "Astral", "Kinetic", "Ethereal", "Sentient", "Dissociative", "Lucid", "Ephemeral", "Prismatic", "Temporal", "Visceral", "Symbiotic", "Nebulous", "Quantum", "Sonic", "Abyssal", "Celestial", "Dimensional", "Esoteric", "Holographic", "Infinite", "Luminous", "Mystic", "Nomadic", "Primordial", "Radiant", "Spectral", "Tectonic", "Velvet", "Ambient", "Analog", "Anomalous", "Bionic", "Binaural", "Chaotic", "Cognitive", "Cosmic", "Cyborgian", "Digital", "Dissonant", "Dynamic", "Echoing", "Elastic", "Electric", "Electronic", "Energetic", "Ergodic", "Fluid", "Galactic", "Generative", "Geometric", "Glitchy", "Harmonic", "Hypnotic", "Interstellar", "Isotropic", "Kinematic", "Latent", "Magnetic", "Mechanical", "Melodic", "Microtonal", "Modular", "Morphing", "Neural", "Noetic", "Nonlinear", "Oscillating", "Parametric", "Phasing", "Polyphonic", "Pulsating", "Resonant", "Rhythmic", "Seismic", "Solar", "Spatial", "Stochastic", "Subatomic", "Subliminal", "Symmetric", "Synchronous", "Synthetic", "Tactile", "Thermodynamic", "Transcendent", "Transient", "Translucent", "Ultraviolet", "Undulating", "Vibrational", "Viscous", "Volatile", "Warped"]
TRACK_NOUNS = ["Mycelium", "Resonance", "Monolith", "Algorithm", "Synthesis", "Anomaly", "Parallax", "Tesseract", "Coda", "Matrix", "Odyssey", "Paradigm", "Nexus", "Vertex", "Zenith", "Aether", "Bastion", "Catalyst", "Cipher", "Crucible", "Enigma", "Epoch", "Labyrinth", "Mirage", "Oblivion", "Oracle", "Pantheon", "Quasar", "Relic", "Sanctuary", "Talisman", "Vortex", "Warp", "Zephyr", "Amplitude", "Aperture", "Approximation", "Array", "Artifact", "Automaton", "Bandwidth", "Biosphere", "Cadence", "Calculus", "Cascade", "Circuit", "Cluster", "Cognition", "Cohesion", "Construct", "Continuum", "Cortex", "Cosmos", "Cycle", "Data", "Decay", "Density", "Dialectic", "Diffraction", "Diode", "Echo", "Emanation", "Emulsion", "Entropy", "Equation", "Equilibrium", "Ether", "Feedback", "Field", "Fission", "Formula", "Fracture", "Frequency", "Friction", "Fusion", "Galaxy", "Genesis", "Geometry", "Gradient", "Grid", "Harmonic", "Helix", "Hemisphere", "Heuristic", "Hologram", "Illusion", "Impulse", "Inertia", "Infinity", "Isotope", "Iteration", "Kinematics", "Kinetics", "Logic", "Luminescence", "Magnetism", "Manifold", "Mechanics", "Memory", "Meridian", "Microcosm", "Modulation", "Momentum", "Monad", "Morphology", "Mutation", "Nebula", "Node", "Nucleus", "Orbit", "Oscillation", "Overtone", "Paradox", "Particle", "Pattern", "Phase", "Phenomenon", "Photon", "Plasma", "Polarity", "Polygon", "Polymer", "Prism", "Probability", "Protocol", "Pulsar", "Pulse", "Quantum", "Quotient", "Radiation", "Ratio", "Reaction", "Refraction", "Resonator", "Reticulum", "Rhythm", "Sequence", "Signal", "Simulation", "Singularity", "Spectrum", "Sphere", "Structure", "Symmetry", "Synapse", "Synergy", "Syntax", "System", "Tangent", "Telemetry", "Topology", "Trajectory", "Transceiver", "Transient", "Transmission", "Trellis", "Undulation", "Universe", "Vacuum", "Variable", "Vector", "Velocity", "Vibration", "Void", "Waveform", "Wavelength", "Zone"]

def generate_track_name() -> str:
    patterns = [
        lambda: f"{random.choice(TRACK_ADJECTIVES)} {random.choice(TRACK_NOUNS)}",
        lambda: f"{random.choice(TRACK_PREFIXES)}{random.choice(TRACK_SUFFIXES)}",
        lambda: f"{random.choice(TRACK_PREFIXES)}-{random.choice(TRACK_NOUNS)}",
        lambda: f"The {random.choice(TRACK_ADJECTIVES)} {random.choice(TRACK_NOUNS)}",
        lambda: f"{random.choice(TRACK_NOUNS)} of the {random.choice(TRACK_NOUNS)}",
    ]
    return random.choice(patterns)()

# =============================================================================
# GENERATION ENGINE
# =============================================================================

# How many items to pick from each category: (min, max)
CATEGORY_CONFIG = {
    "genre":      (GENRE_CORE,        1, 3),
    "tempo":      (TEMPO_FEEL,        1, 2),
    "sound":      (SOUND_DESIGN,      2, 4),
    "percussion": (PERCUSSION,        1, 3),
    "bass":       (BASS_TEXTURE,      1, 2),
    "mood":       (ATMOSPHERE_MOOD,   2, 4),
    "production": (PRODUCTION,        1, 3),
    "melodic":    (MELODIC_HARMONIC,  1, 3),
    "structure":  (STRUCTURAL,        1, 2),
}

# Some categories can occasionally be skipped entirely for variety
SKIPPABLE = {"production", "melodic", "structure", "bass"}
SKIP_CHANCE = 0.15  # 15% chance to skip a skippable category


def generate_prompt(history: set = None) -> tuple[str, set]:
    """
    Generate a single diverse prompt. Tracks used terms in `history`
    to avoid repetition across a batch.
    """
    if history is None:
        history = set()

    chosen = []

    for cat_name, (pool, min_pick, max_pick) in CATEGORY_CONFIG.items():
        # Occasionally skip non-essential categories
        if cat_name in SKIPPABLE and random.random() < SKIP_CHANCE:
            continue

        # Filter out recently used terms
        available = [t for t in pool if t not in history]
        if len(available) < min_pick:
            # If we've exhausted the pool, allow reuse but still randomize
            available = list(pool)

        count = random.randint(min_pick, min(max_pick, len(available)))
        picks = random.sample(available, count)

        chosen.extend(picks)
        history.update(picks)

    # Shuffle final order so categories aren't always in the same sequence
    random.shuffle(chosen)

    # Enforce a reasonable prompt length (Suno handles ~20-30 terms well)
    max_terms = random.randint(14, 22)
    if len(chosen) > max_terms:
        chosen = chosen[:max_terms]

    prompt = ", ".join(chosen)
    return prompt, history


def generate_batch(count: int = 1, markdown: bool = False) -> str:
    """Generate multiple prompts with cross-prompt diversity."""
    history = set()
    results = []

    for i in range(count):
        prompt, history = generate_prompt(history)
        track_name = generate_track_name()

        if count > 5:
            # Reset history periodically in large batches to avoid exhaustion
            if i % 5 == 4:
                history = set()

        results.append((track_name, prompt))

    if markdown:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
        lines = [f"## Suno Prompts — {timestamp}\n"]
        for track_name, p in results:
            lines.append(f"**{track_name}**")
            lines.append(f"```text\n{p}\n```\n")
        return "\n".join(lines)
    else:
        return "\n\n".join(
            f"--- {track_name} ---\n{p}" for track_name, p in results
        )


# =============================================================================
# CLI
# =============================================================================

if __name__ == "__main__":
    count = 1
    markdown = False

    args = sys.argv[1:]
    if "--md" in args:
        markdown = True
        args.remove("--md")
    if args:
        try:
            count = int(args[0])
        except ValueError:
            print(f"Usage: {sys.argv[0]} [count] [--md]")
            sys.exit(1)

    output = generate_batch(count, markdown)
    print(output)
