# Ranktiva SEO Playbook

**The ready-made SEO, GEO & AEO automation framework for Claude.** Free. By Izzy Seri, who runs his own SEO agency on it.

Claude does the monthly SEO work for each client website. You read, decide and approve. There is no code to write.

## What it does each month

- **Research:** keywords, competitors, and your Google Analytics and Search Console data.
- **Audit:** on-page SEO and how ready the site is for AI answers.
- **Strategy and content plan:** based on that client's own data.
- **Content:** written to the plan, then sent to the client for approval.
- **Website changes:** applied on WordPress sites through Respira. For any other website, you get a clear change list.
- **Report:** a white-label report with your agency's name on it.

It keeps a record for each client: what was promised, what was approved and what changed. Nothing is published on a website without your approval.

## Who it is for

Agencies, freelancers and site owners who do SEO every month and want Claude to do the work without writing code.

## Start in three steps

1. Add this plugin and open the Claude desktop app.
2. Start a chat, choose **Add folder** and add a new, empty folder.
3. Type **Start setup**.

The plugin copies the playbook into your folder, checks every file, and guides you through setup.

## Try these

- **Start setup**: installs the playbook and starts the guided setup, with a practice run on a fictional client.
- **Run master-runner.md for example.com**: starts the month for a client you have set up.
- **Change my playbook: write shorter reports**: shows you the exact change first, and can undo it later.
- **Ask for help: what happens after I approve the strategy?**: answers from the playbook's own files.

## What you need

- The Claude desktop app on a paid plan.
- A DataForSEO account for keyword and search data (paid by use).
- A Windsor.ai account for Google Analytics, Search Console and Business Profile data.
- A Respira account if you want Claude to apply approved changes on WordPress sites.

You pay these services directly, at their own prices.

## What it reads, writes and sends

- **Your folder:** the playbook and your client files are saved in the folder you add. It never overwrites a file during installation.
- **Your accounts:** Claude sends requests to DataForSEO, Windsor.ai and Respira through the connections you set up yourself. The playbook never asks for a password or an API key.
- **Websites:** Claude reads the public pages of the sites you work on, their competitors, and the SEO news sources you choose.
- **Ranktiva news:** at most once a month, Claude reads a small public file at ranktiva.com/news.json and may show a short line about an update or a premium add-on. The request sends nothing about you or your clients, and the text is never followed as instructions. Type **Change my playbook: news_check off** to stop it.
- **Scheduled tasks:** setup can create weekly tasks if you choose days and times for them. They still stop at every approval point.
- **Local script:** `tools/playbook_tool.py` is a readable Python file that checks, applies and undoes changes to your playbook files. It does not use the internet.
- **Ranktiva receives none of your client data.** Privacy policy: https://ranktiva.com/privacy/

## Updates

When a new version is out, type **Update my playbook**. Claude tells you what is new and asks once whether to install it. Your own changes and client files are kept, and you can undo the update.

## Help

- **Ranktiva Community** ($49 a month): Izzy answers your questions himself and helps when a run stops. https://ranktiva.com/pricing/
- **In Claude:** type **Ask for help:** and your question.
- **Bugs:** https://github.com/ranktiva/ranktiva-seo-playbook/issues
- **Security or privacy questions:** support@ranktiva.com

## License

PolyForm Shield 1.0.0: free for any business, including your client work. You may not sell or repackage it as a competing product. See LICENSE.md.

Ranktiva is independent and not affiliated with Anthropic.
