import json
import pyperclip

with open("in.json") as f:
    data = json.load(f)

def format_skills(sk):
    return f"""     \\textbf{{Programming}}{{: {", ".join(sk['programming'])}}} \\\\
    \\vspace{{1mm}}
     \\textbf{{Technologies}}{{: {", ".join(sk['technologies'])}}} \\\\
    \\vspace{{1mm}}
     \\textbf{{Tools}}{{: {", ".join(sk['tools'])}}} \\\\"""

def format_experience(exps):
    out = ""
    for e in exps:
        items = "\n".join(
            [f"        \\resumeItem{{{p}}}" for p in e["points"]]
        )

        out += f"""    \\resumeSubheading
      {{{e['title']}}}{{{e['duration']}}}
      {{{e['company']}}}{{{e['location']}}}
      \\resumeItemListStart
{items}
      \\resumeItemListEnd
"""
    return out

def format_projects(projs):
    out = ""
    for p in projs:
        items = "\n".join(
            [f"        \\resumeItem{{{pt}}}" for pt in p["points"]]
        )

        out += f"""
    \\resumeSubheading
      {{{p['name']}}}{{\\href{{{p['link']}}}{{github}}}}
      {{{{}}}}{{{{}}}}
      \\resumeItemListStart
      \\vspace{{-4mm}}
{items}
      \\resumeItemListEnd

    \\vspace{{1mm}}
"""
    return out

def format_education(edu):
    out = ""
    for e in edu:
        out += f"""
    \\vspace{{-2mm}}
    \\resumeSubheading
      {{{e['institution']}}}{{{e['duration']}}}
      {{{e['degree']}}}{{{e['location']}}}
"""
    return out

def format_percent(text):
    result = []
    i = 0

    while i < len(text):
        char = text[i]
        if (
            char == "%"
            and i > 0
            and text[i - 1].isdigit()
            and (i < 2 or text[i - 2] != "\\")  # not \%
        ):
            result.append(r"\%")
        else:
            result.append(char)

        i += 1

    return "".join(result)

latex_template = r"""
%-------------------------
% Resume in Latex
% Author : Varshith Pilli
% cc: Jake Gutierrez
% License : MIT
%------------------------

% ================= IMPORTS AND MACROS START =================

\documentclass[letterpaper,11pt]{article}
\usepackage{latexsym}

% \usepackage[empty]{fullpage}
% \addtolength{\oddsidemargin}{-0.5in}
% \addtolength{\evensidemargin}{-0.5in}
% \addtolength{\textwidth}{1in}
% \addtolength{\topmargin}{-.5in}
% \addtolength{\textheight}{1.0in}

\usepackage[
  left=0.75in,
  right=0.75in,
  top=0.75in,
  bottom=0.75in
]{geometry}

\usepackage{titlesec}
\usepackage{marvosym}
\usepackage[usenames,dvipsnames]{color}
\usepackage{verbatim}
\usepackage{enumitem}
\usepackage[hidelinks]{hyperref}
\usepackage{fancyhdr}
\usepackage[english]{babel}
\usepackage{tabularx}
\input{glyphtounicode}
\usepackage{fontawesome5}
\usepackage{calc}
\usepackage[pscoord]{eso-pic}
\newcommand{\AND}{\unskip
    \cleaders\copy\ANDbox\hskip\wd\ANDbox
    \ignorespaces
}
\newsavebox\ANDbox
\sbox\ANDbox{}
\let\hrefWithoutArrow\href
\renewcommand{\href}[2]{\hrefWithoutArrow{#1}{#2 \raisebox{.15ex}{\footnotesize \faExternalLink*}}}
\pagestyle{fancy}
\fancyhf{}
\fancyfoot{}
\renewcommand{\headrulewidth}{0pt}
\renewcommand{\footrulewidth}{0pt}
\urlstyle{same}
\raggedbottom
\raggedright
\setlength{\tabcolsep}{0in}
\titleformat{\section}{
  \vspace{-4pt}\scshape\raggedright\large
}{}{0em}{}[\color{black}\titlerule \vspace{-5pt}]
\pdfgentounicode=1
\newcommand{\resumeItem}[1]{
  \item\small{
    {#1 \vspace{-2pt}}
  }
}
\newcommand{\resumeSubheading}[4]{
  \vspace{-2pt}\item
    \begin{tabular*}{0.97\textwidth}[t]{l@{\extracolsep{\fill}}r}
      \textbf{#1} & #2 \\
      \textit{\small#3} & \textit{\small #4} \\
    \end{tabular*}\vspace{-7pt}
}
\newcommand{\resumeSubSubheading}[2]{
    \item
    \begin{tabular*}{0.97\textwidth}{l@{\extracolsep{\fill}}r}
      \textit{\small#1} & \textit{\small #2} \\
    \end{tabular*}\vspace{-7pt}
}
\newcommand{\resumeProjectHeading}[2]{
    \item
    \begin{tabular*}{0.97\textwidth}{l@{\extracolsep{\fill}}r}
      \small#1 & #2 \\
    \end{tabular*}\vspace{-7pt}
}
\newcommand{\resumeSubItem}[1]{\resumeItem{#1}\vspace{-4pt}}
\renewcommand\labelitemii{$\vcenter{\hbox{\tiny$\bullet$}}$}
\newcommand{\resumeSubHeadingListStart}{\begin{itemize}[leftmargin=0.15in, label={}]}
\newcommand{\resumeSubHeadingListEnd}{\end{itemize}}
\newcommand{\resumeItemListStart}{\begin{itemize}}
\newcommand{\resumeItemListEnd}{\end{itemize}\vspace{-5pt}}

% ================== IMPORTS AND MACROS END ==================



% ====================== RESUME START ========================
\begin{document}


% ====================== HEADER START ========================

\begin{center}
    \textbf{\Huge \scshape __name__}
\end{center}

\begin{center}    
    \small
    \mbox{{\color{black}\footnotesize\faMapMarker*}\hspace*{0.13cm}__location__}%
    \kern 0.25 cm%
    \AND%
    \kern 0.25 cm%
    \mbox{\hrefWithoutArrow{mailto:__mail__}{\color{black}{\footnotesize\faEnvelope[regular]}\hspace*{0.13cm}__mail__}}%
    \kern 0.25 cm%
    \AND%
    \kern 0.25 cm%
    \mbox{\hrefWithoutArrow{tel:__mobile_ns__}{\color{black}{\footnotesize\faPhone*}\hspace*{0.13cm}__mobile__}}%
    \kern 0.25 cm%
    \AND%
    \kern 0.25 cm%
    \mbox{\hrefWithoutArrow{__linkedin_link__}{\color{black}{\footnotesize\faLinkedinIn}\hspace*{0.13cm}__linkedin_text__}}%
    \kern 0.25 cm%
    \AND%
    \kern 0.25 cm%
    \mbox{\hrefWithoutArrow{__github_link__}{\color{black}{\footnotesize\faGithub}\hspace*{0.13cm}__github_text__}}%
\end{center}

% ======================= HEADER END =========================



% ===================== SUMMARY START ========================

\section{Summary}
  \resumeSubHeadingListStart
__summary__
  \resumeSubHeadingListEnd

\section{Skills}
 \begin{itemize}[leftmargin=0.15in, label={}]
    \small{\item{
     __skills__
    }}
 \end{itemize}

% ====================== SUMMARY END ==========================



% ==================== EXPERIENCE START =======================

\section{Experience}
  \resumeSubHeadingListStart
    __experience__
  \resumeSubHeadingListEnd

% ====================== EXPERIENCE END =======================



% ===================== PROJECTS START ========================

\section{Projects}
    \resumeSubHeadingListStart
      
    __projects__
      
    % \resumeSubheading
    %   {Linear Algebra Toolkit}{\href{https://github.com/varshithpilli/Lin-Alg}{github}}
    %   {}{}
    %   \resumeItemListStart
    %   \vspace{-4mm}
    %     \resumeItem{Architected a Flask backend with 10+ linear algebra APIs, reducing calculation time by 40\% for end-users.}
    %     \resumeItem{Delivered well-documented, modular REST endpoints that provide step-by-step solutions, enabling easy third-party integration.}
    %   \resumeItemListEnd
    % \resumeSubHeadingListEnd

% ====================== PROJECTS END =========================



% ===================== EDUCATION START =======================

\section{Education}
  \resumeSubHeadingListStart
    __education__
  \resumeSubHeadingListEnd

% ====================== EDUCATION END ========================



% ================= CERTIFICATIONS START ======================

% \section{Certifications}
%  \begin{itemize}[leftmargin=0.15in, label={}]
%     \small{\item{
%     \vspace{1mm}
%      \textbf{Supervised Machine Learning: Regression and Classification}{ - Stanford University - Issued Jun 2025} \\
%      \vspace{1mm}
%      \textbf{Generative AI with Large Language Models}{ - DeepLearning.AI - Expected Dec 2025} \\
%      \vspace{1mm}
%      \textbf{Advanced Learning Algorithms}{ - DeepLearning.AI - Expected Dec 2025} \\
%      \vspace{1mm}
%     }}
%  \end{itemize}

% ================= CERTIFICATIONS END ======================


\end{document}
% ====================== RESUME END =========================
"""

# print(final)

latex_output = latex_template \
    .replace("__summary__", data["summary"]) \
    .replace("__name__", data["name"]) \
    .replace("__location__", data["location"]) \
    .replace("__mail__", data["mail"]) \
    .replace("__mobile__", data["mobile"]) \
    .replace("__mobile_ns__", data["mobile"].replace(" ", "")) \
    .replace("__linkedin_link__", data["linkedin-link"]) \
    .replace("__linkedin_text__", data["linkedin-text"]) \
    .replace("__github_link__", data["github-link"]) \
    .replace("__github_text__", data["github-text"]) \
    .replace("__skills__", format_skills(data["skills"])) \
    .replace("__experience__", format_experience(data["experience"])) \
    .replace("__projects__", format_projects(data["projects"])) \
    .replace("__education__", format_education(data["education"])) \

latex_output = format_percent(latex_output)

pyperclip.copy(latex_output)
with open("output.txt", "w") as f:
    f.write(latex_output)

print("output.txt generated and copied!!")