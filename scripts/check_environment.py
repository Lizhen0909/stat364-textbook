"""Offline smoke checks: imports, numerical interoperability, model forward/backward."""
import argparse
import importlib
import importlib.metadata as metadata
import platform
import sys


def check_environment(apps=False, viz=False, gpu=False, quantization=False):
    assert sys.version_info[:2] == (3, 12), 'Select the course Python 3.12 kernel.'
    print('Python:', sys.version.split()[0], '|', platform.system(), platform.machine())
    print('Interpreter:', sys.executable)
    modules = ['numpy', 'torch', 'transformers', 'datasets', 'ipykernel', 'jupyterlab']
    if not gpu:
        modules += ['scipy', 'pandas', 'matplotlib', 'sklearn', 'gensim', 'nltk', 'ipywidgets']
    if apps:
        modules += ['sentence_transformers', 'langchain', 'langchain_ollama']
    if viz:
        modules += ['seaborn', 'plotly', 'umap', 'torchsummary', 'tensorboard']
    if gpu:
        modules += ['accelerate', 'peft']
    if quantization:
        modules += ['bitsandbytes']
    for name in modules:
        importlib.import_module(name)
        print('Import OK:', name)
    import numpy as np
    import torch
    from transformers import GPT2Config, GPT2LMHeadModel
    for name in ['numpy', 'torch', 'transformers', 'datasets']:
        print(name, metadata.version(name))
    torch.set_num_threads(2)
    torch.manual_seed(364)
    if gpu:
        assert torch.cuda.is_available(), 'NVIDIA CUDA is unavailable; check the driver and selected GPU environment.'
        device = 'cuda'
    elif torch.backends.mps.is_available():
        device = 'mps'
    else:
        device = 'cpu'
    print('Device:', device)
    a = np.array([1., 2., 3.], dtype=np.float32)
    np.testing.assert_allclose((torch.from_numpy(a).to(device) * 2).cpu().numpy(), a * 2)
    model = GPT2LMHeadModel(GPT2Config(vocab_size=32, n_positions=16, n_embd=16, n_layer=1, n_head=2)).to(device)
    tokens = torch.tensor([[1, 2, 3, 4]], device=device)
    loss = model(tokens, labels=tokens).loss
    assert torch.isfinite(loss).item(), 'Non-finite model loss'
    loss.backward()
    assert any(p.grad is not None for p in model.parameters())
    print('Tiny transformer forward/backward OK; loss:', round(loss.item(), 4))
    if not gpu:
        from gensim.models import Word2Vec
        embedding = Word2Vec([['language', 'model'], ['small', 'model']], vector_size=8, min_count=1, workers=1, seed=364)
        assert embedding.wv['model'].shape == (8,)
        print('Gensim training OK')
    if gpu:
        from peft import LoraConfig, get_peft_model
        adapted = get_peft_model(model, LoraConfig(r=2, lora_alpha=4, target_modules=['c_attn'], fan_in_fan_out=True))
        assert any(p.requires_grad for n, p in adapted.named_parameters() if 'lora_' in n)
        print('LoRA adapter construction OK')
    if quantization:
        import bitsandbytes as bnb
        layer = bnb.nn.Linear4bit(16, 8, quant_type='nf4').to('cuda')
        output = layer(torch.randn(2, 16, device='cuda'))
        assert torch.isfinite(output).all().item()
        print('4-bit CUDA operation OK')
    print('PASS: selected environment smoke checks. Full assignments and external services require separate testing.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    for name in ['apps', 'viz', 'gpu', 'quantization']:
        parser.add_argument('--' + name, action='store_true')
    args = parser.parse_args()
    if args.quantization and not args.gpu:
        parser.error('--quantization requires --gpu')
    check_environment(**vars(args))
