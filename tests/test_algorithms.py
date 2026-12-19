"""Functional checks on synthetic inputs, without running plotting cells."""
import ast
import json
from pathlib import Path
import unittest

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
notebook = json.loads((ROOT / 'IP1_notebook.ipynb').read_text(encoding='utf-8'))
# Compile the actual function definitions from the notebook; no duplicate implementation.
namespace = {'cv2': cv2, 'np': np, 'rng': np.random.default_rng(42)}
for cell in notebook['cells']:
    if cell['cell_type'] == 'code':
        tree = ast.parse(''.join(cell['source']))
        definitions = [node for node in tree.body if isinstance(node, ast.FunctionDef)]
        exec(compile(ast.Module(body=definitions, type_ignores=[]), '<notebook-functions>', 'exec'), namespace)


class Algorithms(unittest.TestCase):
    def test_zero_distortion_preserves_pixels(self):
        grid = namespace['crear_grilla'](160, 160, 20)
        np.testing.assert_array_equal(grid, namespace['distorsionar'](grid, 0))

    def test_radial_round_trip_improves_both_signs(self):
        grid = namespace['crear_grilla'](200, 200, 25)
        for coefficient in [-0.2, 0.2]:
            with self.subTest(k1=coefficient):
                distorted = namespace['distorsionar'](grid, coefficient)
                corrected = namespace['corregir_distorsion'](distorted, coefficient)
                before, _ = namespace['error_reconstruccion'](grid, distorted)
                after, _ = namespace['error_reconstruccion'](grid, corrected)
                self.assertLess(after, before * 0.5)

    def test_otsu_agrees_with_opencv(self):
        gray = np.repeat(np.arange(256, dtype=np.uint8), 10).reshape(40, 64)
        expected, _ = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        self.assertEqual(int(np.argmax(namespace['varianza_interclase'](gray))), int(expected))

    def test_red_wraparound_and_component_count(self):
        hsv = np.zeros((100, 150, 3), dtype=np.uint8)
        hsv[10:40, 10:40] = (178, 255, 255)
        hsv[50:80, 50:80] = (3, 255, 255)
        hsv[10:40, 100:130] = (60, 255, 255)
        bgr = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
        mask, _ = namespace['segmentar_color'](bgr, 165, 10)
        objects, _, _ = namespace['contar_objetos'](mask)
        self.assertEqual(len(objects), 2)
        self.assertEqual(int(mask[20, 110]), 0)

    def test_noise_is_reproducible(self):
        clean = np.full((50, 50, 3), 128, dtype=np.uint8)
        namespace['rng'] = np.random.default_rng(42)
        first = namespace['agregar_ruido_sal_pimienta'](clean)
        namespace['rng'] = np.random.default_rng(42)
        second = namespace['agregar_ruido_sal_pimienta'](clean)
        np.testing.assert_array_equal(first, second)
        self.assertTrue(np.any(first != clean))

    def test_axial_keeps_green_reference(self):
        image = np.random.default_rng(0).integers(0, 256, (30, 30, 3), dtype=np.uint8)
        degraded = namespace['simular_aberracion_axial'](image)
        corrected = namespace['compensar_aberracion_axial'](degraded, 2, 1.5)
        np.testing.assert_array_equal(corrected[:, :, 1], image[:, :, 1])


if __name__ == '__main__':
    unittest.main()
