// Gamegegevens voor de downloadpagina. Pas dit aan zodra de echte build er is.
export const DOWNLOAD = {
  // Tijdelijk Word-bestand als testdownload. Later vervangen door de gamebuild,
  // bijvoorbeeld '/downloads/luchtparkour-v1.0.zip' of een externe URL.
  file: '/downloads/luchtparkour-testdownload.docx',
  fileName: 'luchtparkour-testdownload.docx',
  isTestDownload: true,
  size: 'ca. 10 KB',
  platform: 'Windows (Unreal Engine build)',
}

// Nieuwste gameversie + geschiedenis (COULD).
export const VERSIONS = [
  { version: '0.1.0', date: '2026-12-10', note: 'Eerste testversie met munten en account koppelen.' },
  { version: '0.0.1', date: '2026-11-20', note: 'Prototype met basisparkour en low-poly level.' },
]

// Screenshots (SHOULD). Zet een echte afbeelding in public/screenshots en vul src in.
export const SCREENSHOTS = [
  { title: 'Wolkenlevel', src: '' },
  { title: 'Zwevende platforms', src: '' },
  { title: 'Muntenjacht', src: '' },
]
