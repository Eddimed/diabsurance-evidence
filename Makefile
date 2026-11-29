# Makefile for the Diabsurance evidence dossier
#
# Targets:
#   make                     build exec_brief_de.pdf
#   make exec_brief_de.pdf   render exec_brief_de.md (German) to PDF
#   make clean               remove build artefacts
#
# Only the German variant (exec_brief_de.md) is maintained. Any other
# "<name>.md" in the repo root can be rendered the same way with
# `make <name>.pdf`; the pattern rule below is language-agnostic.
#
# GNU sed is assumed (`sed -i` without a backup suffix). On macOS/BSD sed,
# install GNU sed (gsed) and run `make SED=gsed`.
#
# One-time tooling install:
#   pandoc 3.1+   sudo apt install pandoc
#   typst         single Rust binary; install into ~/.local/bin without sudo:
#                 curl -fsSL https://github.com/typst/typst/releases/latest/download/typst-x86_64-unknown-linux-musl.tar.xz \
#                     -o /tmp/typst.tar.xz && \
#                   tar -xf /tmp/typst.tar.xz -C /tmp/ && \
#                   cp /tmp/typst-*/typst ~/.local/bin/ && \
#                   chmod +x ~/.local/bin/typst

# Make `typst` resolve when installed in the user-local prefix.
PATH := $(HOME)/.local/bin:$(PATH)

SED ?= sed
PANDOC ?= pandoc
TYPST ?= typst

PANDOC_META := pandoc/typst-meta.yaml

# Embedded figure shared by all language variants of the brief.
EXEC_BRIEF_FIG := plots/output/fig1_mortality_ratios.png

.PHONY: all clean

all: exec_brief_de.pdf

# Pattern rule: any "<name>.pdf" target builds from "<name>.md" through the
# pandoc -> typst pipeline. Language-agnostic.
%.pdf: %.md $(PANDOC_META) $(EXEC_BRIEF_FIG)
	@# -f markdown-implicit_figures disables pandoc's default behaviour
	@# of turning a paragraph-level image into a typst figure with the
	@# alt-text as auto-caption. Without it, the markdown's own
	@# **Figure 1.** / **Abbildung 1.** paragraph below the image and
	@# pandoc's auto-caption both render in the PDF — duplicate captions.
	@# GitHub's markdown renderer ignores alt-text, so disabling
	@# implicit_figures keeps the alt-text accessible to screen readers
	@# without producing a visible second caption in the PDF.
	$(PANDOC) $< -f markdown-implicit_figures -t typst -s --wrap=none \
	  --resource-path=. \
	  --metadata-file=$(PANDOC_META) \
	  -o $*.typ
	@# Pandoc 3.1's typst writer does not escape "~", which typst
	@# treats as a non-breaking space token. The markdown source uses
	@# "~" as the "approximately" prefix ("~70 % reduction",
	@# "~96 % of pediatric T1D", "~⅓ pediatric", "~10.7 % continuous
	@# use"). Escape "~" -> "\~" before typst sees the file so each
	@# one renders as a literal tilde.
	$(SED) -i 's/~/\\~/g' $*.typ
	@# Center the embedded image horizontally. Pandoc's typst writer
	@# emits "#image(...)" which is left-aligned by default; wrapping
	@# in "#align(center)[...]" yields a centered figure on the page.
	$(SED) -i 's|^#image(\(.*\))$$|#align(center)[#image(\1)]|' $*.typ
	$(TYPST) compile $*.typ $@
	rm -f $*.typ
	@echo "Rendered: $@"

clean:
	rm -f exec_brief.pdf exec_brief.typ exec_brief_de.pdf exec_brief_de.typ
	@echo "Cleaned exec_brief{,_de}.{pdf,typ}"
