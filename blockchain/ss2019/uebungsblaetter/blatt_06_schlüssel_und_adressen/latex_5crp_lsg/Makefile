TOP	=	../..
SEM	=	1819
NAME=	aikw
HOMEPAGE=	../Website/$(SEM)_$(NAME)/
TEXINC  =
SFILES 	=	P_Bl_01.tex \
			P_Bl_02.tex \
			P_Bl_03.tex \
			P_Bl_04.tex \
			P_Bl_05.tex \
			P_Bl_06.tex \
			P_Bl_06_lsg.tex \
			P_Bl_07.tex \
			P_Bl_08.tex \
			P_Bl_09.tex \
			P_Bl_10.tex \
			P_Bl_11.tex

DIAGS	=
FIGS 	=
export TEXINPUTS	:= $(TOP)/styles:./styles:$(TEXINPUTS)
VPATH		=	.:./figs:./pics
EXTRA_EPS	=

.PHONY:	publish

#LOESG=$(SFILES:.tex=-loesg.tex)
FILES:=$(SFILES) #$(LOESG)

PDF:=$(FILES:.tex=.pdf)

CLEAN		=	$(foreach i, $(PDF), \
				$(i:.pdf=.vrb) \
				$(i:.pdf=.nav) \
				$(i:.pdf=.snm) \
				$(i:.pdf=.fls) \
				$(i:.pdf=.log) \
				$(i:.pdf=.aux) \
				$(i:.pdf=.out) \
				$(i:.pdf=.toc) \
				$(i:.pdf=.fdb_latexmk) $(FIGS_PDF))

CLOBBER		=	$(foreach i, $(PDF), \
				$(i:.pdf=.pdf))


publish:	$(PDF)
	cp $(FILES:.tex=.pdf) $(HOMEPAGE)

%.pdf: %.tex
	echo TEXINPUTS=$(TEXINPUTS)
	latexmk -pdf $<

clean:
		$(RM) $(CLEAN)
clobber:	clean
		$(RM) $(CLOBBER)


#%-loesg.tex: %.tex
#	sed -es/\usepackage{uebungen}/\usepackage[solution]{uebungen}/ $< >$@
