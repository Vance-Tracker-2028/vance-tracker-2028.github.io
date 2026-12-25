"""Shared copy for compact myth cards and full-story pages. Do not invent facts."""

from extra_pages import esc, page_shell, read_more


def myths():
    return [
        {
            "slug": "couch",
            "n": 1,
            "title_html": "That <cite>Hillbilly Elegy</cite> describes a sexual encounter with a couch",
            "title_plain": "That Hillbilly Elegy describes a sexual encounter with a couch",
            "desc": "The full record of the false claim that JD Vance wrote in Hillbilly Elegy about a sexual encounter with a couch, with fact-checks from Snopes and PolitiFact and a reading of the book.",
            "said_short": "On July 15, 2024, an X user claimed that <cite>Hillbilly Elegy</cite>, pages 179–181, described a sexual act with “an inside-out latex glove shoved between two couch cushions.” Illinois Gov. JB Pritzker later repeated the “obsession with couches” line on television.",
            "verdict": "False: the passage isn’t in the book.",
            "bullets": [
                "Snopes rated the original rumor false. PolitiFact, reviewing Pritzker’s repetition, rated it Pants on Fire.",
                "PolitiFact read pages 179–181 of a 2016 paperback: they describe Vance’s arrival at Ohio State, not a couch. A digital search found ten uses of “couch,” none matching the rumor.",
                "The original poster followed the claim with a “Just Go On the Internet and Tell Lies” meme. A later “first edition” page was a faked e-book edit.",
                "The Associated Press published a fact-check, then removed it for editing-process reasons — not because the rumor was true.",
            ],
            "sources_html": (
                'Fact-checks: <a href="https://www.snopes.com/fact-check/jd-vance-couch-cushions/">Snopes, July 23, 2024 (updated July 26)</a> · '
                '<a href="https://www.politifact.com/factchecks/2024/jul/31/jb-pritzker/pritzker-repeats-a-baseless-claim-about-jd-vance-a/">PolitiFact, July 31, 2024 (Pants on Fire)</a> · related: '
                '<a href="https://www.snopes.com/fact-check/jd-vance-hillbilly-elegy-first-edition-couch-erotica/">Snopes on the fake first-edition page, July 26, 2024</a>. '
                "Primary evidence: PolitiFact’s reading of the 2016 paperback, pages 179–181, and its search of the digital edition. "
                "Pritzker’s remarks are quoted from PolitiFact’s review of ABC’s <cite>This Week</cite>, July 28, 2024."
            ),
            "said_full": (
                "<blockquote>On July 15, 2024 — the day Donald Trump named Vance as his running mate — an X user, "
                "@rickrudescalves, claimed that Vance’s 2016 memoir admitted, on pages 179–181, to a sexual act involving "
                "“an inside-out latex glove shoved between two couch cushions.”</blockquote>\n"
                '            <p class="who">Who spread it: the original X post, then other users who repeated it as if it were in the book. '
                "Illinois Gov. JB Pritzker amplified it on television, telling ABC’s <cite>This Week</cite> on July 28, 2024, "
                "that Trump’s running mate was “getting known for his obsession with couches.” He also joked about a "
                "“Couches Against Trump” Zoom at a July 29 fundraiser. A later variant circulated a fake page said to be from a first edition or galley proof.</p>"
            ),
            "true_full": (
                "<p>The passage does not exist, in the 2016 edition or in the first edition. Snopes rated the original rumor false. "
                "PolitiFact, reviewing Pritzker’s repetition, rated it Pants on Fire and said the claim “surfaced on social media in a satirical post.”</p>\n"
                "            <p>PolitiFact searched a digital copy of the 2016 book and found ten uses of the word “couch,” none in the sense of the rumor, "
                "and no uses of “sofa,” “lounge,” “settee,” or “love seat.” It then read pages 179–181 in a 2016 paperback. Those pages describe Vance’s arrival "
                "at Ohio State, orientation, Columbus’s proximity to Middletown, roommates, financial-aid forms, an interest in law school, and a job at the Ohio Statehouse "
                "— and they do not mention a couch.</p>\n"
                "            <p>The original poster later followed the claim with the “Just Go On the Internet and Tell Lies” meme, which Snopes, citing Know Your Meme, "
                "treated as a signal that he was joking. NewsGuard, cited by PolitiFact, also traced the claim to a satirical post.</p>\n"
                "            <p>A later image, passed off as a first-edition or galley page about the “eroticism” of couch cushions, was fake. Snopes reported that an X user "
                "who circulated scans later described them as “a simple edit of an e-book copy.” The book still contains no such passage.</p>\n"
                "            <p>The Associated Press published a fact-check of the rumor on July 24, 2024, then removed it. The notice on the page, as reported by Snopes, "
                "said the story “did not go through our standard editing process and has been removed.” That withdrawal was about AP’s editing process, not a finding that the rumor was true.</p>"
            ),
            "timeline": [
                (
                    "July 15, 2024",
                    "X user @rickrudescalves posts the claim, citing pages 179–181 of <cite>Hillbilly Elegy</cite>, on the day Donald Trump named Vance as his running mate.",
                ),
                (
                    "Shortly after",
                    "The same poster follows the claim with the “Just Go On the Internet and Tell Lies” meme, which Snopes, citing Know Your Meme, treated as a signal that he was joking.",
                ),
                ("July 23, 2024", "Snopes rates the rumor false (updated July 26)."),
                (
                    "July 24, 2024",
                    "The Associated Press publishes a fact-check, then later removes it. The notice, as reported by Snopes, said the story “did not go through our standard editing process and has been removed.”",
                ),
                (
                    "July 26, 2024",
                    "Snopes publishes a related check on a fake “first edition” or galley page; an X user who circulated scans later described them as “a simple edit of an e-book copy.”",
                ),
                (
                    "July 28, 2024",
                    "Illinois Gov. JB Pritzker tells ABC’s <cite>This Week</cite> that Vance was “getting known for his obsession with couches.”",
                ),
                ("July 29, 2024", "Pritzker jokes about a “Couches Against Trump” Zoom at a fundraiser."),
                (
                    "July 31, 2024",
                    "PolitiFact, reviewing Pritzker’s repetition, rates the claim Pants on Fire and reports that pages 179–181 of a 2016 paperback describe Vance’s arrival at Ohio State and do not mention a couch.",
                ),
            ],
            "evidence": (
                "Primary evidence is the book itself, as opened by the fact-checkers: PolitiFact searched a digital copy of the 2016 edition "
                "(ten uses of “couch,” none in the sense of the rumor; no uses of “sofa,” “lounge,” “settee,” or “love seat”) and read pages 179–181 "
                "in a 2016 paperback. Those pages describe Vance’s arrival at Ohio State, orientation, Columbus’s proximity to Middletown, roommates, "
                "financial-aid forms, an interest in law school, and a job at the Ohio Statehouse. Snopes likewise found no such passage in the 2016 edition "
                "or the first edition. Pritzker’s televised remarks are quoted from PolitiFact’s review of ABC’s <cite>This Week</cite>, July 28, 2024."
            ),
        },
        {
            "slug": "name",
            "n": 2,
            "title_html": "That he changed his name three times to hide who he is",
            "title_plain": "That he changed his name three times to hide who he is",
            "desc": "The full record of the 2024 meme claiming JD Vance changed his name three times to hide who he is, with Snopes, the Associated Press, and official records.",
            "said_short": "A 2024 meme said he was “born as James Donald Bowman,” became “Jimmy Hamel,” and became JD Vance “when he married his wife,” as if he were hiding something.",
            "verdict": "Mixture: he was born James Donald Bowman, but he did not officially change his name three times, or when he married.",
            "bullets": [
                "He was born James Donald Bowman on Aug. 2, 1984, in Middletown, Ohio, named in part for his biological father.",
                "The first official change came when his stepfather, Robert Hamel, adopted him; he became James David Hamel in 1990, the year he started kindergarten, and used that name through high school.",
                "The second official change, to Vance — his grandmother’s family name — became legal in April 2013, a year before he married. “Jimmy Hamel” is not in the record. Dropping the periods in “J.D.” was stylistic, not a third legal change.",
                "Snopes rated the meme a mixture. The Associated Press, using Ohio vital records and documents from his school, the Marine Corps, Ohio State, and Yale, reported the same timeline.",
            ],
            "sources_html": (
                'Fact-check and reporting: <a href="https://www.snopes.com/fact-check/jd-vance-born-james-donald-bowman/">Snopes, Aug. 16, 2024</a> · '
                '<a href="https://apnews.com/article/election-2024-republicans-vice-president-vance-name-359c3d1361c94f5d2d1e9798b7854477">Associated Press, July 26, 2024</a> '
                '(opened via a <a href="https://web.archive.org/web/20240727041018/https://apnews.com/article/election-2024-republicans-vice-president-vance-name-359c3d1361c94f5d2d1e9798b7854477">July 27, 2024 archived copy</a>). '
                "Primary evidence: Ohio vital-records finding and campaign confirmation reported by the AP; Vance’s own account in <cite>Hillbilly Elegy</cite>, as quoted by Snopes and the AP; and "
                '<a href="https://www.middletowncityschools.com/middletown-high-school-news/entry/jd-vance-middletown-high-school-graduate-elected-vice-president/">Middletown City Schools</a>, Nov. 6, 2024. '
                'Additional reporting: <a href="https://www.nytimes.com/2024/07/15/us/politics/jd-vance-name.html">The New York Times, July 15, 2024</a> '
                '(opened via a <a href="https://web.archive.org/web/20240719203813/https://www.nytimes.com/2024/07/15/us/politics/jd-vance-name.html">July 19, 2024 archived copy</a>).'
            ),
            "said_full": (
                "<blockquote>A 2024 social-media meme said Vance was “born as James Donald Bowman,” then “changed middle name to David,” "
                "“changed name again to Jimmy Hamel,” and “changed name to JD Vance 10 years ago when he married his wife.” One version was titled "
                "“WHO ARE YOU?” and asked whether he was “hiding” something.</blockquote>\n"
                '            <p class="who">Who spread it: widely shared image macros on X and similar posts in the summer of 2024, after Vance became the Republican vice-presidential nominee. '
                "Snopes examined a post that had more than 51,000 views when it was reviewed, and readers sent in close variants of the same meme.</p>"
            ),
            "true_full": (
                "<p>He was born James Donald Bowman, in Middletown, Ohio, on Aug. 2, 1984, named in part for his biological father. That much of the meme is true. The rest mixes up the legal record and invents a motive.</p>\n"
                "            <p>There were two official name changes, not three, and neither was a disguise. The first came when his stepfather, Robert Hamel, adopted him. His mother changed his name to James David Hamel — keeping the initials “J.D.,” which were already his nickname. Middletown City Schools, his hometown district, says that change happened in 1990, the year he started kindergarten, and that James David Hamel is the name he used throughout school. He graduated from Middletown High School in 2003. The Associated Press, which reviewed documentation and Ohio vital records, reported that the only birth certificate on file for him at the state’s vital-statistics office reads James David Hamel, because the adoption removed the Bowman name from the public record.</p>\n"
                "            <p>The meme’s “Jimmy Hamel” is not a name in that record. The second official change, to Vance — his grandmother Bonnie Blanton Vance’s family name — became legal in April 2013, as he was about to graduate from Yale Law School, a year before he married. His spokesperson, Taylor Van Kirk, told the AP that it “didn’t happen on his wedding day in 2014, as the book implies.” Dropping the periods in “J.D.” later on was a stylistic preference, not a third legal change. His legal name is James David Vance.</p>\n"
                "            <p>Snopes rated the meme a mixture: true that he was born James Donald Bowman; false that he officially changed his name three times, or that the last change came “when he married.” The AP’s reporting, built on state records and documents from his school, the Marine Corps, Ohio State, and Yale, matches that timeline.</p>"
            ),
            "timeline": [
                ("Aug. 2, 1984", "Born James Donald Bowman in Middletown, Ohio, named in part for his biological father, according to the Associated Press."),
                ("1990", "Middletown City Schools says that, the year he started kindergarten, his mother renamed him James David Hamel, the name he used throughout school. He graduated from Middletown High School in 2003."),
                ("April 2013", "The second official change, to Vance — his grandmother Bonnie Blanton Vance’s family name — became legal as he was about to graduate from Yale Law School, a year before he married, his spokesperson Taylor Van Kirk told the AP."),
                ("Later", "Dropping the periods in “J.D.” was a stylistic preference, not a third legal change. His legal name is James David Vance."),
                ("Summer 2024", "A meme claiming three name changes, including “Jimmy Hamel” and a change “when he married his wife,” spreads after Vance becomes the Republican vice-presidential nominee. Snopes reviewed a post with more than 51,000 views, and close variants."),
                ("July 15, 2024", "The New York Times reports the name history (opened via a July 19, 2024 archived copy)."),
                ("July 26, 2024", "The Associated Press publishes its records-based account (opened via a July 27, 2024 archived copy), including the Ohio vital-records finding that the only birth certificate on file reads James David Hamel."),
                ("Aug. 16, 2024", "Snopes rates the meme a mixture: true that he was born James Donald Bowman; false that he officially changed his name three times, or that the last change came “when he married.”"),
                ("Nov. 6, 2024", "Middletown City Schools publishes a graduate profile restating the 1984 birth name and the 1990 change to James David Hamel."),
            ],
            "evidence": (
                "Primary evidence, as opened or reported in the sources above: the Associated Press reviewed documentation and Ohio vital records and reported that the only birth certificate on file at the state’s vital-statistics office reads James David Hamel, because the adoption removed the Bowman name from the public record. Campaign spokesperson Taylor Van Kirk told the AP the change to Vance became official in April 2013, not on his wedding day in 2014. Vance’s own account in <cite>Hillbilly Elegy</cite> is quoted by Snopes and the AP. Middletown City Schools, his hometown district, says he was born James Donald Bowman in 1984, was renamed James David Hamel in 1990, and used that name throughout school, graduating in 2003."
            ),
        },
        {
            "slug": "dog",
            "n": 3,
            "title_html": "That he admitted his dog Atlas was a campaign “rent-a-dog”",
            "title_plain": "That he admitted his dog Atlas was a campaign “rent-a-dog”",
            "desc": "The full record of the claim that JD Vance admitted his dog Atlas was a campaign rent-a-dog, with fact-checks from PolitiFact and FactCheck.org and quotes from the interview.",
            "said_short": "In mid-September 2024, short clips of Vance’s interview with Tucker Carlson were posted as if he had admitted that his German shepherd, Atlas, was “a rent-a-dog that was given to me by the campaign.”",
            "verdict": "False: the clip was cut to hide a joke about an online rumor.",
            "bullets": [
                "In the full interview, Vance said he “found out on the internet” that Atlas was supposedly a rent-a-dog, then that the family “got him when he was an 8-week-old puppy.”",
                "PolitiFact rated the claim False and wrote that “the video was deceptively edited.”",
                "FactCheck.org reached the same conclusion: the posts “misrepresent” his comments.",
                "A Vance spokesman told PolitiFact the family got Atlas as an 8-week-old puppy in January 2024 — before Vance became the vice-presidential nominee.",
            ],
            "sources_html": (
                'Fact-checks: <a href="https://www.politifact.com/factchecks/2024/sep/22/social-media/jd-vances-german-shepherd-atlas-is-his-actual-dog/">PolitiFact, Sept. 22, 2024 (False)</a> · '
                '<a href="https://www.factcheck.org/2024/09/posts-misrepresent-vances-comments-about-his-pet-dog/">FactCheck.org, Sept. 24, 2024</a>. '
                "Primary evidence: the Sept. 18, 2024 Carlson interview, as quoted in full by both fact-checks. This item does not rely on Snopes."
            ),
            "said_full": (
                "<blockquote>In mid-September 2024, short clips of Vance’s interview with Tucker Carlson were posted as if Vance had admitted that his German shepherd, Atlas, was “a rent-a-dog that was given to me by the campaign to make me seem like I’m a dog fan.”</blockquote>\n"
                '            <p class="who">Who spread it: videos and captions on TikTok, Threads, and X around Sept. 21, 2024, cut from a Sept. 18 interview on Carlson’s Rumble show. One Threads caption said, “The campaign got JD a dog to make him appear more human.” Another said, “JD Vance admits he has a ‘rent-a-dog.’”</p>'
            ),
            "true_full": (
                "<p>The clips were cut in a way that hid the setup. In the full interview, Vance was mocking an online rumor, not confessing to it. He introduced the dog by saying, “this is Atlas, which I found out on the internet a few weeks ago that he’s actually a rent-a-dog that was given to me by the campaign to make me seem like I’m a dog fan.” He then said, “Of course, we got him when he was an 8-week-old puppy,” and that it was “shocking” anyone would think otherwise.</p>\n"
                "            <p>PolitiFact rated the claim False and wrote that “the video was deceptively edited.” FactCheck.org reached the same conclusion: the posts “misrepresent” the comments. A Vance spokesman told PolitiFact the family got Atlas as an 8-week-old puppy in January 2024 — before Vance became the vice-presidential nominee.</p>"
            ),
            "timeline": [
                ("January 2024", "A Vance spokesman told PolitiFact the family got Atlas as an 8-week-old puppy, before Vance became the vice-presidential nominee."),
                ("Sept. 18, 2024", "Vance appears with Atlas in an interview with Tucker Carlson on Carlson’s Rumble show and jokes about the online rumor, then says the family got the dog as an 8-week-old puppy."),
                ("Around Sept. 21, 2024", "Short clips and captions circulate on TikTok, Threads, and X as if Vance had admitted the dog was a campaign “rent-a-dog.” One Threads caption said, “The campaign got JD a dog to make him appear more human.”"),
                ("Sept. 22, 2024", "PolitiFact rates the claim False and writes that “the video was deceptively edited.”"),
                ("Sept. 24, 2024", "FactCheck.org concludes that the posts “misrepresent” Vance’s comments. This item does not rely on Snopes."),
            ],
            "evidence": (
                "Primary evidence is the Sept. 18, 2024 Carlson interview, as quoted in full by both fact-checks. Vance introduced the dog by saying, “this is Atlas, which I found out on the internet a few weeks ago that he’s actually a rent-a-dog that was given to me by the campaign to make me seem like I’m a dog fan.” He then said, “Of course, we got him when he was an 8-week-old puppy,” and that it was “shocking” anyone would think otherwise. A Vance spokesman told PolitiFact the family got Atlas as an 8-week-old puppy in January 2024."
            ),
        },
        {
            "slug": "bootstraps-health-care",
            "n": 4,
            "title_html": "That JD Vance is a “lefty” who wants socialist health care and turned on the bootstraps story",
            "title_plain": "That JD Vance is a lefty who wants socialist health care and turned on the bootstraps story",
            "desc": "What JD Vance actually said at Samford University on Dec. 1, 2026 about bootstraps and health care, and the record of his Marine Corps service and Ohio State jobs, with the C-SPAN recording, NBC News, POLITICO, Hillbilly Elegy, and a U.S. Marine Corps spokesperson.",
            "said_short": "After his Dec. 1, 2026 speech at Samford University, some conservative critics said Vance “trashes the conservative movement,” said it was “not conservative,” or sounded like Barack Obama. A follow-on X post by @EJColMill claimed he “is not the guy who pulled himself by his bootstraps,” enlisted “to get a free ride in college,” and “didn’t work a job in college because he ‘deserved a break’ and wasn’t ‘going to work for low wage.’”",
            "verdict": "Out of context: he said to celebrate success and help those left behind, and urged Republicans to “get there first” on health care so voters don’t turn to a socialist.",
            "bullets": [
                "On bootstraps he said, “We should celebrate success. We can, and we do. But opportunity cannot mean that one person climbs the ladder.” He then told his own story of a mother taken away by police and said “good things came to those who worked hard for them.” (C-SPAN recording.)",
                "On health care he said Republicans’ “implicit message” is “that only a socialist will address health care costs,” and urged the party to “get there first and fight for American health care for all of our citizens.” (POLITICO.) Press reports say he gave no detailed legislative plan.",
                "He said the White House push to “fix health care” had been dismissed by Republican congressmen as a “Democrat issue”; a senior White House official told NBC News his remarks are “consistent with what the president believes.”",
                "Where critics land is a real policy debate: Dana Loesch argued celebrating self-reliance and helping others isn’t “either/or,” and Sen. Eric Schmitt said Vance was “spot on.” This item sets out what was said; it does not rate who is right.",
                "A follow-on post claimed he joined the Marines “to get a free ride in college” and “didn’t work a job in college.” The opened record is the opposite: he served nearly four years (Sept. 22, 2003–Sept. 21, 2007), including a six-month Iraq tour as a combat correspondent, then used the earned G.I. Bill — and still worked multiple jobs at Ohio State, graduating summa cum laude in one year and eleven months.",
            ],
            "sources_html": (
                'Primary evidence: <a href="https://archive.org/details/CSPAN2_20261202_033400_Vice_President_JD_Vance_Delivers_Remarks_in_Birmingham_Alabama">C-SPAN2 recording, “Vice President JD Vance Delivers Remarks in Birmingham, Alabama,” Dec. 1, 2026 (archive.org, with transcript)</a> · '
                '<a href="https://archive.org/details/CSPAN_20261201_232200_Vice_President_JD_Vance_Delivers_Remarks_in_Birmingham_Alabama">C-SPAN, 6:22–7:06 PM ET (archive.org)</a>. '
                'News reports: <a href="https://www.nbcnews.com/politics/jd-vance/vance-challenges-democrats-republicans-potential-2028-preview-rcna612235">NBC News, Dec. 1, 2026</a> · '
                '<a href="https://www.politico.com/news/2026/12/01/vance-calls-on-gop-to-fight-for-health-care-for-all-before-a-communist-does-01186960">POLITICO, Dec. 1, 2026</a> · '
                '<a href="https://www.mixedtimes.com/politics/jd-vance-calls-for-gop-to-support-health-care-for-all-americans">Breitbart report, republished by Mixed Times, Dec. 1, 2026</a>. '
                'Reaction posts on X: <a href="https://x.com/marklevinshow/status/2127877648877596907">Mark Levin</a> · '
                '<a href="https://x.com/DLoesch/status/2127841321360478352">Dana Loesch</a> · '
                '<a href="https://x.com/marcthiessen/status/2127898211675161068">Marc Thiessen</a> · '
                '<a href="https://x.com/Eric_Schmitt/status/2127864406759334380">Sen. Eric Schmitt</a>. '
                'Biographical record: <a href="https://www.usatoday.com/story/news/factcheck/2024/08/16/jd-vance-tim-walz-military-awards-fact-check/74827508007/">USA TODAY fact-check, Aug. 16, 2024, citing U.S. Marine Corps spokesperson Yvonne Carlock</a> · '
                '<a href="https://www.cnn.com/2024/08/17/politics/inside-the-formative-military-service-of-vance-and-walz">CNN, Aug. 17, 2024</a> · '
                '<a href="https://www.whitehouse.gov/administration/jd-vance/">White House biography</a> · '
                '<a href="https://www.military.com/undertheradar/2016/09/j-d-vance-learned-marine-corps">Military.com excerpt of <cite>Hillbilly Elegy</cite></a> · '
                '<a href="https://www.ontheissues.org/Economic/JD_Vance_Government_Reform.htm">OnTheIssues excerpt of <cite>Hillbilly Elegy</cite>, pp. 181–182</a> · '
                '<a href="https://www.dispatch.com/story/news/politics/2024/07/12/jd-vance-could-be-trumps-running-mate-see-his-columbus-ties/74378515007/">Columbus Dispatch, July 15, 2024</a> · '
                'Chapter 11 summaries: <a href="https://www.litcharts.com/lit/hillbilly-elegy/chapter-11">LitCharts</a> · <a href="https://www.gradesaver.com/hillbilly-elegy/study-guide/summary-chapter-11">GradeSaver</a>. '
                'The biographical post: <a href="https://x.com/EJColMill/status/2127974373617209520">@EJColMill, Dec. 1, 2026, 7:53 PM PT</a>. '
                "This is an “in context” item, not a fact-checker’s rating."
            ),
            "said_full": (
                "<blockquote>Mark R. Levin (@marklevinshow, 5.0M followers), Dec. 1, 2026: “Now Vance trashes the conservative movement, which he does not understand or comprehend. Game on! We don’t need two big-government socialists representing both parties.”</blockquote>\n"
                '            <p class="who">Others who pushed back: Dana Loesch (1.3M followers) wrote that Vance was “quibbling with Reagan here. Celebrating self-reliance isn’t ‘ignoring’ those still working to BE self-reliant. It’s not an either/or choice.” Marc Thiessen (105,826 followers) quoted the same clip and wrote, “This is not conservative.” Laura Loomer said the speech “was all about ‘hope and change’,” and James Lindsay called it “straight Obama.” '
                "On the other side, Sen. Eric Schmitt (R-Mo.) told colleagues to watch the speech because Vance is “spot on here.” The widely quoted post of the clip (518K views) carries only the text up to “ignoring those left behind.”</p>"
                '            <blockquote>@EJColMill (Elisha Miller, about 450 followers), quoting that clip on Dec. 1, 2026 at 7:53 PM PT: “Btw, JD Vance is not the guy who pulled himself by his bootstraps. He did serve in the marines — which is honorable and should not be dismissed — but… he suggests he only did so to get a free ride in college and openly admitted that he didn’t work a job in college because he ‘deserved a break’ and wasn’t ‘going to work for low wage.’” <a href="https://x.com/EJColMill/status/2127974373617209520">The post</a> is below this tracker’s usual 50,000-follower bar; it is featured here because it was sent in as a claim to check, and because it is a specific charge about his record.</blockquote>'
            ),
            "true_full": (
                "<p>Vance spoke for roughly 45 minutes at Samford University, a Christian college in Homewood, Ala. NBC News called it his first speech since the midterms and “a potential 2028 preview.”</p>\n"
                "            <p><strong>On bootstraps.</strong> He began with his own childhood: “I remember as a little boy, watching as my own mom was carried away by police officers.” He said he prayed and “knew things would get better because in America, good things came to those who worked hard for them.” Then he said: “Our conservative movement loves to talk about the kid who pulled themselves up by their bootstraps. But that’s actually, in my view, a problem, because if there’s one sin our politics has indulged in over my lifetime, it is celebrating that person who pulls themselves up by their bootstraps while ignoring those left behind. <em>We should celebrate success. We can, and we do.</em> But opportunity cannot mean that one person climbs the ladder. It has to mean the chance for every single American to have a family and to build a life in this country that all of us love.” (C-SPAN transcript.) He also said, “not every poor child from Middletown, Ohio, is going to become the vice president of the United States,” but “every poor child should be able to own a home and start a family.”</p>\n"
                "            <p><strong>On health care.</strong> He argued that Washington “kills an idea” by labeling it, using the 2016 attacks on Donald Trump’s health plan (Trump said he would not let people “die in the streets”) as the example. He said he sat in the Oval Office as Trump told congressmen to fix health care and they called it a “Democrat issue”: “Well, you know what? We got killed anyways. So maybe we should have just listened to the president… and we should have addressed the health care crisis when we had the chance.” (Breitbart report.) Then, in POLITICO’s quote: “if you tell people that only a communist will lower their health insurance premiums, then eventually they’re going to elect a communist to do the job. For the sake of our country, for the sake of the people that we love, we should get there first and fight for American health care for all of our citizens.”</p>\n"
                "            <p>The speech did not lay out a detailed health-care bill. One report, from Dissenter News citing The Washington Post, says he suggested sending federal subsidies “straight to Americans instead of giant insurance companies.” It also listed capping credit-card interest rates, a family caregiver tax credit and expanding “Trump accounts.” We have not opened the Post piece, so treat those details as that outlet’s account.</p>\n"
                "            <p><strong>Not a break with Trump.</strong> NBC News says Vance “repeatedly defended” the president, praised Trump while saying voters want government to “move faster,” and ended the event by imitating Trump’s dance. A senior White House official told NBC: “POTUS has said that he wants results and wants people to feel it. It’s the same thing.”</p>\n"
                "            <p><strong>What is a fair disagreement.</strong> Whether “health care for all” should mean more government, market reform or something in between is exactly what the critics and Vance’s defenders are arguing about. Talking Points Memo, from the left, called the speech misleading about Trump’s record; some on the right say it departs from Reagan-style conservatism. This page does not settle that. It only corrects the idea that he rejected success stories or proposed socialism in the speech.</p>"
                "            <p><strong>On the Marines-and-college claim.</strong> The @EJColMill post makes three biographical claims. The opened record answers each of them.</p>"
                "            <p>First, “he only did so to get a free ride in college.” A U.S. Marine Corps spokesperson, Yvonne Carlock, told USA TODAY that Vance served nearly four years, from Sept. 22, 2003, to Sept. 21, 2007, reached corporal (E-4), and that his military occupational specialty was combat correspondent. He received six awards, including the Iraq Campaign Medal and the Navy and Marine Corps Achievement Medal. CNN, interviewing Marines who served with him, reported a six-month Iraq deployment in 2005 in public affairs. The official White House biography says that after high school he “served his country honorably by enlisting in the United States Marine Corps, serving for four years with a tour in Iraq,” then “used the GI Bill to attend The Ohio State University.” The G.I. Bill is an earned veterans’ education benefit after service, not a gift. In <cite>Hillbilly Elegy</cite>, as excerpted by Military.com, Vance wrote that he enlisted in part because he “wasn’t ready for adulthood,” didn’t know how to complete financial-aid forms, and that a cousin who was a Marine veteran advised him to consider the Corps. He also wrote about 9/11 and the prospect of going to war. The G.I. Bill was part of the path; “only… a free ride” is not what the record shows.</p>"
                "            <p>Second, that he “didn’t work a job in college.” That is false in the sources opened here. OnTheIssues quotes <cite>Hillbilly Elegy</cite>, pages 181–182: “Though the GI Bill paid for a significant chunk of my education, and Ohio State charged relatively little to an in-state resident, I still needed to cover about twenty thousand dollars of expenses on my own. I took a job at the Ohio Statehouse, working for a remarkably kind senator from the Cincinnati area named Bob Schuler.” The Columbus Dispatch, quoting the same chapter, reports that he “got a second job to pay his bills,” and quotes him: “I liked staying up late to work on assignments, waking up early after only three or four hours of sleep, and patting myself on the back for being able to do it.” Independent chapter summaries (LitCharts and GradeSaver) add that the second job was at a nonprofit advocating for abused and neglected children, and that he later took a third job as an SAT tutor and left the lower-paying Statehouse job because the tutoring paid more — the opposite of refusing to work.</p>"
                "            <p>Third, that he “openly admitted” he skipped college jobs because he “deserved a break” and wasn’t “going to work for low wage.” Those quoted phrases were not found in the memoir excerpts, news profiles, or chapter summaries opened for this update. If they appear somewhere we have not opened, they should be shown in context. What the opened sources do show is that he worked multiple jobs, carried a heavy course load, and, the Dispatch reports, graduated summa cum laude with a double major in political science and philosophy in August 2009, after taking summer classes and more than a double full-time load some semesters. LitCharts and GradeSaver put the time at Ohio State at one year and eleven months (orientation in September 2007, per the Dispatch).</p>"
                "            <p>None of that requires pretending he did it alone. In the Samford speech itself he said success should be celebrated and that “opportunity cannot mean that one person climbs the ladder.” The biographical post does not refute that. It misstates the service and work record that the memoir and the Marine Corps already put on paper.</p>"
            ),
            "timeline": [
                ("Nov. 21, 2026", "President Trump reposts Sen.-elect Abdul El-Sayed’s (D-Mich.) “TrumpCare” health-care graphic on Truth Social (per Breitbart)."),
                ("Nov. 30, 2026", "Vance meets El-Sayed on Capitol Hill; both sides describe the conversation as constructive (NBC News)."),
                ("Dec. 1, 10:20 AM PT", "@greg_price11 posts a 90-second clip of the bootstraps passage; it reaches 518K views. The text of his post ends at “ignoring those left behind.”"),
                ("Dec. 1, 11:04 AM PT", "Dana Loesch quote-posts the clip: “Vance is quibbling with Reagan here.”"),
                ("Dec. 1, 12:00 PM PT", "Laura Loomer compares the speech to “hope and change”; James Lindsay quotes the clip with “Wow, straight Obama.”"),
                ("Dec. 1, 1:08 PM PT", "POLITICO reports on the “get there first” health-care passage."),
                ("Dec. 1, 1:29 PM PT", "Mark Levin quotes Loesch’s post: “We don’t need two big-government socialists representing both parties.”"),
                ("Dec. 1, 2:50 PM PT", "Marc Thiessen quote-posts the clip: “This is not conservative.”"),
                ("Dec. 1, 3:22 PM PT", "C-SPAN airs the full speech (6:22 PM ET); a recording and transcript are archived at archive.org."),
                ("Dec. 1, 7:53 PM PT", "@EJColMill, quoting the Greg Price clip, claims Vance “is not the guy who pulled himself by his bootstraps,” enlisted “to get a free ride in college,” and “didn’t work a job in college.” The post has a small audience (about 450 followers; 8 likes when opened). The biographical claims are addressed above."),
            ],
            "evidence": (
                "The primary record is the C-SPAN2 recording of the full remarks and its machine-made transcript, archived at archive.org. The bootstraps quotes above match that transcript and NBC News’s and The Christian Post’s write-ups. The health-care quotes are from POLITICO’s Dec. 1 report and match Breitbart’s write-up. "
                "Posts by Mark Levin, Dana Loesch, Marc Thiessen, Eric Schmitt and @EJColMill were opened on X on Dec. 1–2, 2026; engagement counts are in the tracker entries. The Marine Corps dates, rank, MOS and awards come from USA TODAY’s Aug. 16, 2024 fact-check, which quotes Marine Corps spokesperson Yvonne Carlock. The six-month 2005 Iraq tour and public-affairs role are from CNN’s Aug. 17, 2024 report. The G.I. Bill and Statehouse job quotations are from OnTheIssues’ excerpt of Hillbilly Elegy, pages 181–182; the second-job and graduation details are from the Columbus Dispatch’s reading of Chapter 11. LitCharts and GradeSaver are used only as independent chapter summaries of the third job and the “one year and eleven months” timeframe. The phrases “deserved a break” and “going to work for low wage,” as attributed to Vance in the @EJColMill post, were not found in those opened sources."
            ),
        },
        {
            "slug": "peter-thiel",
            "n": 5,
            "title_html": "That JD Vance is controlled by Peter Thiel and Big Tech",
            "title_plain": "That JD Vance is controlled by Peter Thiel and Big Tech",
            "desc": "The record behind the claim that JD Vance is compromised or controlled by billionaire investor Peter Thiel and Silicon Valley tech money — covering Thiel's 2022 Senate backing, his 2024 non-donation, and Vance's Big Tech antitrust record.",
            "said_short": "Critics on both the left and the populist right claim Vance is compromised or controlled by billionaire investor Peter Thiel and Silicon Valley tech money, pointing to his venture-capital career and Thiel’s $15 million super PAC backing in Ohio’s 2022 Senate race.",
            "verdict": "Misleading: Thiel backed Vance early, but Vance broke with Big Tech orthodoxy and Thiel sat out 2024.",
            "bullets": [
                "The early ties are real and public: Vance worked at Thiel’s Mithril Capital (2015–2017), co-founded Cincinnati-based Narya Capital in 2019 with Thiel among its backers, and received about $15 million in independent super PAC support from Thiel in his 2022 Ohio Senate race (CBS News; Forbes; Roll Call).",
                "Thiel did not bankroll the 2024 Trump–Vance ticket: he stepped back from political donations in 2024 and turned down a $10 million Trump campaign request, prompting Vance to urge him in an August 2024 Financial Times interview to “get off the sidelines” (Forbes).",
                "In the Senate, Vance became an outspoken Big Tech critic: he praised Biden FTC Chair Lina Khan’s antitrust enforcement, backed breaking up dominant tech monopolies, pushed to curtail Section 230, and opposed tech-industry “digital trade” provisions in global trade talks (Roll Call; NY Post; TIME).",
                "His economic populism—tariffs, pro-family child care subsidies, low-income broadband funding (Affordable Connectivity Program), and bipartisan child online-safety legislation—repeatedly broke with traditional Silicon Valley libertarian orthodoxy (Roll Call; TIME).",
            ],
            "sources_html": (
                'Reporting: <a href="https://www.rollcall.com/2024/07/17/once-a-tech-investor-vance-is-now-big-tech-critic">Roll Call, July 17, 2024</a> · '
                '<a href="https://www.forbes.com/sites/maryroeloffs/2024/08/29/jd-vance-presses-billionaire-peter-thiel-for-campaign-donations-get-off-the-sidelines/">Forbes, Aug. 29, 2024</a> · '
                '<a href="https://www.cbsnews.com/news/jd-vance-trump-vp-peter-thiel-billionaire/">CBS News, July 16, 2024</a> · '
                '<a href="https://nypost.com/2024/10/15/us-news/j-d-vance-hints-elon-musk-and-lina-khan-could-be-in-trump-admin-i-agree-with-them-both-on-some-issues/">New York Post, Oct. 15, 2024</a> · '
                '<a href="https://time.com/6999104/jd-vance-trump-business-community-separation/">TIME, July 2024</a>.'
            ),
            "said_full": (
                "<blockquote>“JD Vance is owned by Peter Thiel and Silicon Valley billionaires.”</blockquote>\n"
                '            <p class="who">Who spreads it: Democratic operatives, corporate-media commentators, and rival right-wing critics on X who argue that because Thiel mentored Vance, employed him in venture capital, and spent $15 million on a super PAC during Ohio’s 2022 Senate race, Vance must be carrying water for Thiel and Big Tech in the White House.</p>'
            ),
            "true_full": (
                "<p>Vance’s early professional and financial ties to Peter Thiel are documented and never hidden: after law school and a stint in law, Vance joined Thiel’s Mithril Capital in 2015, later co-founded the Cincinnati-based investment firm Narya Capital in 2019 with Thiel among its investors, and benefited from roughly $15 million that Thiel put into an independent super PAC during the 2022 Ohio Senate race (CBS News; Forbes; Roll Call).</p>\n"
                "            <p>Where the “compromised puppet” narrative breaks down is on both money and policy. First, Thiel did not fund the 2024 Trump–Vance campaign. Forbes reported on Aug. 29, 2024, that Thiel publicly stepped back from 2024 political donations and turned down a $10 million request from the Trump campaign—leaving Vance to publicly press his former mentor in a <cite>Financial Times</cite> interview to “get off the sidelines.”</p>\n"
                "            <p>Second, Vance’s actual legislative and policy record has repeatedly alarmed Big Tech and corporate business leaders rather than serving them. As Roll Call documented in July 2024, Vance became a vocal proponent of breaking up Big Tech companies, praised Biden FTC Chair Lina Khan’s aggressive antitrust enforcement (telling reporters in October 2024 he agreed with her on key anti-monopoly issues, per the New York Post), backed curtailing social-media platforms’ Section 230 liability shield, co-sponsored bipartisan child online-safety legislation, and wrote to Commerce Secretary Gina Raimondo and USTR Katherine Tai in May 2023 opposing tech-industry “digital trade” rules in international treaties.</p>\n"
                "            <p>TIME similarly reported that Vance’s selection as Trump’s running mate unsettled corporate and Wall Street leaders precisely because of his populist breaks with laissez-faire orthodoxy—from tariffs and anti-monopoly enforcement to supporting the Affordable Connectivity Program for low-income broadband and championing pro-family subsidies such as the December 2026 HHS stay-at-home parent child care rule. Early donor backing is not proof of policy capture when the officeholder’s record runs directly against the industry’s core lobbying priorities.</p>"
            ),
            "timeline": [
                ("2015–2017", "Vance works in venture capital at Mithril Capital, co-founded by Peter Thiel (Forbes; CBS News)."),
                ("2019", "Vance co-founds Cincinnati-based Narya Capital with backing from Thiel and other investors (Roll Call; Forbes)."),
                ("2021–2022", "Thiel donates roughly $15 million to an independent super PAC supporting Vance’s successful 2022 Ohio U.S. Senate race (Forbes; CBS News)."),
                ("May 2023", "In the Senate, Vance writes to Commerce Secretary Gina Raimondo and USTR Katherine Tai opposing Big Tech’s preferred “digital trade” provisions in international agreements (Roll Call)."),
                ("July 2024", "Roll Call and TIME profile Vance as a former tech investor turned vocal Big Tech critic who praises FTC Chair Lina Khan’s antitrust enforcement and backs Section 230 limits and bipartisan child online-safety rules."),
                ("Aug. 29, 2024", "Forbes reports Thiel sat out 2024 campaign funding and declined a $10 million Trump campaign request, prompting Vance to urge him in the Financial Times to “get off the sidelines.”"),
                ("Oct. 15, 2024", "Vance reiterates his independent antitrust posture, telling reporters he agrees with FTC Chair Lina Khan on key anti-monopoly issues (New York Post)."),
            ],
            "evidence": (
                "The 2015–2017 Mithril Capital role, 2019 Narya Capital launch, and roughly $15 million 2022 Senate super PAC donation are documented in Forbes (Aug. 29, 2024), CBS News (July 16, 2024), and Roll Call (July 17, 2024). "
                "Thiel’s decision to sit out 2024 political giving, his refusal of a $10 million Trump campaign request, and Vance’s Financial Times remark urging him to “get off the sidelines” are from Forbes (Aug. 29, 2024). "
                "Vance’s May 2023 letter opposing Big Tech digital-trade provisions, support for the Affordable Connectivity Program, Section 230 criticism, child online-safety co-sponsorship, and antitrust alignment with FTC Chair Lina Khan are documented in Roll Call (July 17, 2024), TIME (July 2024), and the New York Post (Oct. 15, 2024)."
            ),
        },
    ]


def myths_page(updated: str) -> str:
    cards = []
    for m in myths():
        bullets = "".join("<li>%s</li>" % b for b in m["bullets"])
        cards.append(
            """
      <article class="myth-card">
        <header class="myth-card-top">
          <p class="kicker">Myth %s</p>
          <h2>%s</h2>
        </header>
        <div class="myth-grid">
          <div class="myth-col said">
            <h3>What they said</h3>
            <p>%s</p>
          </div>
          <div class="myth-col true">
            <h3>What is true</h3>
            <p class="verdict">%s</p>
            <ul>%s</ul>
            <a class="btn-more" href="myths/%s.html">Read more <span aria-hidden="true">→</span></a>
          </div>
        </div>
        <div class="myth-foot">
          <p class="sources">%s</p>
        </div>
      </article>"""
            % (
                m["n"],
                m["title_html"],
                m["said_short"],
                esc(m["verdict"]),
                bullets,
                m["slug"],
                m["sources_html"],
            )
        )

    intro_more = read_more(
        "<p>Each card has two columns: <strong>What they said</strong> and <strong>What is true</strong>. Open <strong>Read more</strong> for the full story, the timeline, and the primary evidence. For the fact-check items (Myths 1–3) we cite at least two independent fact-checkers, or a fact-checker plus a major news organization, and link the primary evidence they used. Myth 4 is marked “in context”: it relies on the C-SPAN recording and news reports because the dispute is about how to read a speech.</p>"
        '<p class="fine">Last updated %s. Myths 1–3 are claims that fact-checkers examined as stories about Vance, not fact-checks of statements he made about policy or other people. Myth 4 is a labeled exception, added because it is about what he said and how it was characterized. Snopes appears only where it debunks a smear against him, never as the sole source and never as the referee of a criticism of his record.</p>'
        % esc(updated)
    )
    claim_more = read_more(
        "<p>It also does not use fact-checks of <em>Vance’s own claims</em> — for example, statements he made about the 2024 campaign, or claims he repeated about Springfield, Ohio — as “myths about him.” Those are a different question, and they belong in political reporting, not on a list of fabrications about his life.</p>"
    )
    body = """
  <article class="wrap">
    <header class="page-hero">
      <p class="kicker">Setting the record straight</p>
      <h1>Myths, Meet Facts</h1>
      <p>Viral smears about JD Vance, set out as they were told and as the record stands.</p>
      %s
    </header>

    <section class="block">
      %s
    </section>

    <section class="block">
      <h2>What We Don’t Claim</h2>
      <p>It does not collect every harsh joke, policy dispute, or campaign attack.</p>
      %s
    </section>
  </article>
""" % (intro_more, "".join(cards), claim_more)
    return page_shell(
        "Myths, Meet Facts — JD Vance Tracker",
        "Side-by-side fact-checks of viral claims about JD Vance, including the fabricated couch rumor, claims about his name, and the rent-a-dog hoax, with links to Snopes, PolitiFact, the Associated Press, and FactCheck.org.",
        "myths",
        body,
    )


def myth_detail_page(updated: str, m: dict) -> str:
    steps = "".join(
        '<div class="tl"><p class="when">%s</p><p>%s</p></div>' % (when, what)
        for when, what in m["timeline"]
    )
    evidence_html = read_more("<p>%s</p>" % m["evidence"])
    body = """
  <article class="wrap">
    <header class="page-hero">
      <p class="crumb"><a href="../myths.html">← Myths, Meet Facts</a></p>
      <p class="kicker">Myth %s · The whole story</p>
      <h1>%s</h1>
      <p class="verdict">%s</p>
      <p class="fine">Last updated %s.</p>
    </header>

    <section class="block">
      <div class="myth-grid myth-detail-grid">
        <div class="myth-col said">
          <h3>What they said</h3>
          %s
        </div>
        <div class="myth-col true">
          <h3>What is true</h3>
          %s
        </div>
      </div>
    </section>

    <section class="block">
      <h2>The Timeline</h2>
      <div class="timeline">
        %s
      </div>
    </section>

    <section class="block">
      <h2>The Paper Trail</h2>
      <p>The primary record behind this fact-check is cited below.</p>
      %s
    </section>

    <section class="block">
      <h2>The Sources</h2>
      <p class="sources">%s</p>
      <p><a class="btn-more" href="../myths.html">← Back to Myths, Meet Facts</a></p>
    </section>
  </article>
""" % (
        m["n"],
        m["title_html"],
        esc(m["verdict"]),
        esc(updated),
        m["said_full"],
        m["true_full"],
        steps,
        evidence_html,
        m["sources_html"],
    )
    return page_shell(
        "%s — Myths vs. facts — JD Vance Tracker" % m["title_plain"],
        m["desc"],
        "myths",
        body,
        root="../",
    )
