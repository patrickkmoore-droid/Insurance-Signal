# Insurance Signal

Insurance Signal is a proof-of-concept application for identifying emerging insurance consumer issues affecting Texans through analysis of public social-media discussions.

The project is intended to explore whether public posts can provide useful early-warning signals for insurance consumer protection and regulatory intelligence.

## What the prototype does

The current prototype can:

- ingest public insurance-related social-media posts
- classify whether a post represents a consumer insurance complaint
- identify Texas relevance
- identify the insurance carrier and insurance type
- classify issues using a controlled insurance taxonomy
- identify claim, rate, underwriting, billing, service, fraud, and other issues
- estimate potential regulatory relevance, severity, sentiment, and confidence
- normalize insurance carrier names
- aggregate carrier/issue combinations over time
- calculate prototype early-warning signal scores
- generate a weekly regulatory intelligence report
- prevent duplicate posts from being processed repeatedly

## AI / NLP approach

The application uses an existing language model through an API to perform inference and classification of public post text.

Reddit content is not used to train or fine-tune an AI model.

The AI output is constrained by a predefined insurance issue taxonomy and is intended for signal detection rather than automated regulatory decision-making.

## Reddit data use

The intended Reddit integration is read-only.

The application would retrieve a limited set of information from relevant public posts:

- post ID
- subreddit
- title
- body text
- creation timestamp
- post URL

Usernames are not required for the analytical purpose.

The application will not:

- post or comment
- vote
- send messages to Reddit users
- profile or contact individual Redditors
- access private content
- redistribute Reddit data
- use Reddit content for advertising
- train an AI model on Reddit content

Public Reddit posts would be treated as unverified consumer narratives and potential signals, not as evidence that an insurer violated a law or regulation.

## Why the Reddit Data API is needed

A Devvit prototype was created and successfully deployed in a test subreddit.

The core requirement of Insurance Signal, however, is read-only discovery of relevant public insurance discussions across multiple unrelated public subreddits.

The application is not designed to operate within a single community where it has been installed. It needs limited cross-subreddit discovery of recent public posts relevant to Texas insurance issues.

## Current status

The proof of concept currently includes:

1. Data ingestion and deduplication
2. NLP / AI classification
3. Human-labeled evaluation
4. Controlled insurance issue taxonomy
5. Carrier normalization
6. Weekly aggregation
7. Prototype signal scoring
8. Automated regulatory-intelligence report generation
9. Devvit proof-of-concept testing

The initial classifier was evaluated against a manually labeled 30-post test set.

## Privacy and data handling

Sample Reddit post content, human evaluation data, API credentials, local environment files, and generated reports are intentionally excluded from this public repository.

The project is designed to minimize collection and retention of Reddit data and to focus reporting on aggregated insurance issues rather than individual Reddit users.

## Status

Proof of concept / development prototype.

This is an independent proof-of-concept and does not represent an official regulatory system, agency product, or regulatory determination.