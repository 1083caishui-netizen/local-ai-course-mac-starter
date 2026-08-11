# Troubleshooting

This page collects common beginner problems.

## The app opens, but I cannot chat

Likely reason:

You installed the app but did not download or load a model.

What to do:

1. Open the model search or model library.
2. Download a suitable model.
3. Load the model.
4. Start a new chat.

## The download is slow

Likely reasons:

- the model file is large
- the network is unstable
- the remote host is slow

What to do:

1. Keep the Mac awake.
2. Make sure the network is stable.
3. Retry later if it stalls for a long time.

## The Mac becomes warm

This can be normal during local inference. Local AI uses the chip and memory heavily.

What to do:

1. Close unnecessary apps.
2. Try a smaller model.
3. Reduce context length if the app provides that setting.

## The model answers slowly

Try:

1. a smaller model
2. a lower quantization size
3. closing other heavy apps

## I deleted the app, but disk space did not return

Model files may be stored separately from the app.

Check the app's model management page before uninstalling, and remove model files there when possible.

## I confused an organization ID with an API key

Some forms ask for an organization ID. That is not the same as an API key.

Simple difference:

- organization ID: usually starts with `org-`
- API key: usually starts with `sk-`

Do not paste API keys into public issues, screenshots, documents, or forms that ask only for an organization ID.
