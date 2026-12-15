<?php
// Chuẩn bị tồn kho thật trong DB của container demo trước buổi trình bày.
require '/app/vendor/autoload.php';
$app = require '/app/bootstrap/app.php';
$app->make(Illuminate\Contracts\Console\Kernel::class)->bootstrap();

if (!$app->environment('local')) {
    fwrite(STDERR, "Chỉ cho phép chuẩn bị kho trên môi trường local.\n");
    exit(1);
}

$product = App\Models\Product::where('name', 'Combination Pliers')->firstOrFail();
$product->stock = 100;
$product->save();
Illuminate\Support\Facades\Cache::flush();
echo "Kho demo: {$product->name}, stock={$product->stock}\n";
