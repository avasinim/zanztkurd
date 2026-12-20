# Harsini corpus: Table 15 speaker, genre and duration audit — Section 185

**Status:** source-based research audit; not learner-facing course text.  
**Primary source:** Sara Belelli (2021), *The Laki Variety of Harsin: Grammar, Texts, Lexicon*, Table 15, printed p. 227; Chapter 5, printed pp. 231–342.  
**Purpose:** record the synopsis metadata without inferring audio filenames, timestamps, or unsupported speaker-to-file mappings.

## 1. Corpus-level facts

Belelli reports seven selected Harsini texts with a combined duration of **58:53**. The selection criteria included content, recording quality, and fluency. The recordings were made in linear WAV format at 44 kHz using an Olympus LS-11 recorder with built-in microphones. The author describes the recording context as spontaneous and relatively unobtrusive. These are corpus-level facts; they do not establish the sample rate or duration of any individual file in the currently uninspected ZIP archive.

## 2. Table 15 inventory

The following table transcribes the synopsis metadata as available from Table 15. Speaker codes are retained exactly in substance; punctuation and spacing are normalized only where the PDF text extraction splits initials.

| Text | Title | Speaker code(s) | Sex | Age | Genre | Duration |
|---:|---|---|---|---:|---|---:|
| 1 | Nameyna (The felt-made girl) | M.G. / S.S. | F / F | 50 / 62 | Tale of magic (version 1) | 10:00 |
| 2 | Čuwīna (The wooden girl) | F.P. | F | 46 | Tale of magic (version 2) | 10:11 |
| 3 | Šü kačaɫ (The bald groom) | S.S. | F | 62 | Tale of magic | 04:45 |
| 4 | Mā(h) pīšānī (Moon-forehead) | S.S. | F | 62 | Tale of magic | 09:30 |
| 5 | Mardi xīyāɫpardāz (The daydreamer) | M.J. | M | 50 | Anecdote/joke | 04:26 |
| 6 | Žin līva (The crazy wife) | M.J. | M | 50 | Anecdote/joke | 14:17 |
| 7 | Mīmī nařadö (The demonic aunt) | M.G. | F | 50 | Tale of magic | 05:44 |

**Table 15 caution — Text 1:** the first row presents two speaker codes and two age values (M.G./S.S.; F/F; 50/62). This audit preserves the paired metadata and does not decide whether the two narrators jointly perform the version, whether the table's line wrapping causes an apparent pairing, or how the audio is segmented. Texts 3 and 4 also list S.S.; Text 7 lists M.G. This recurrence is compatible with the table but does not independently resolve the internal structure of Text 1.

## 3. Arithmetic cross-check

The seven displayed durations sum to **58:53**, matching the total reported by Belelli:

10:00 + 10:11 + 04:45 + 09:30 + 04:26 + 14:17 + 05:44 = 58:53.

This confirms the duration arithmetic at the synopsis level only. It does not verify durations of individual WAV files.

## 4. Distributional observations (descriptive, not generalizations)

- The table labels five items as tales of magic (including the two explicitly numbered versions of the first two titles) and two as anecdotes/jokes.
- The synopsis lists four distinct speaker codes: M.G., S.S., F.P., and M.J.
- The table's sex/age metadata identify M.G. as F/50, S.S. as F/62, F.P. as F/46, and M.J. as M/50, while the Text 1 row displays M.G./S.S. together.
- The two anecdotes/jokes are both assigned to M.J.; the same speaker code is also shown in the corpus table for Texts 5 and 6.
- These metadata describe this selected corpus and must not be generalized to the Harsin speech community or Laki speakers more broadly.

## 5. Recording and transcription workflow stated by the author

The author reports that all recordings were made in linear WAV format at 44 kHz using an Olympus LS-11 recorder with built-in microphones. The seven selected texts were transcribed roughly and translated into English in situ; uncertain passages were later checked and modified in Italy, consulting native speakers when necessary. The audio was processed using Adobe Audition to reduce background noise, remove meaningless silences, and adjust volume. The transcribed texts were subsequently entered into FLEx for glossing and analysis, with a substantial part of that work performed manually.

This is a summary of the author's reported workflow, not an independent technical inspection of the audio files or annotation project.

## 6. Provenance boundaries and unresolved checks

1. The seven Harsini narrative recordings must remain separate from the additional DoBeS interviews `laki_conv_1` and `laki_conv_2`. Belelli discusses those interviews separately in the fieldwork chapter.
2. Do not assign a WAV filename to a numbered text until the archive's internal inventory and explicit mapping are inspected.
3. Do not derive timestamps from the printed text locators such as [1:20]; these are text annotation references, not verified audio timestamps in this audit.
4. The paired speaker metadata for Text 1 require inspection of the printed Table 15 page and the relevant introductory paragraphs before a definitive account of narrator participation is written.
5. The 44 kHz statement applies to the recording setup reported by the author; archive-level file metadata have not been independently checked.
6. No audio file has been listened to in preparing this audit. No diarization, speaker identification, acoustic measurement, waveform inspection, or alignment is claimed.

## 7. Next reproducible work

- Inspect the printed page image of Table 15 and the introductory paragraph for each text.
- Obtain the official corpus ZIP and inventory its WAV filenames, durations, sample rates, and channel counts without modifying the originals.
- Match WAV files to the seven text titles only where an explicit filename, corpus overview, or unambiguous source metadata supports the match.
- Listen to the relevant recordings and build timestamped text/audio alignment records; preserve uncertain spans rather than guessing.
- Keep the additional DoBeS interviews in a separate inventory.

## References

- Belelli, Sara. 2021. *The Laki Variety of Harsin: Grammar, Texts, Lexicon*. Bamberg Studies in Kurdish Linguistics 2. University of Bamberg Press. Table 15, p. 227; fieldwork and recording procedure, pp. 33–36; Chapter 5, pp. 227–342. DOI: 10.20378/irb-51703.
- Belelli, Sara. 2021. *The Laki Variety of Harsin: Corpus and Sound Files*. University of Bamberg. DOI: 10.48564/unibafd-53x0k-zxv69.

**Disposition:** Table-level speaker/genre/duration inventory and duration arithmetic recorded. Text 1's paired metadata, file-to-text mapping, file-level technical metadata, and audio alignment remain open. Research archive only; no learner catalog, `lessons/index.json`, production data, main branch, or deployed website changed.
