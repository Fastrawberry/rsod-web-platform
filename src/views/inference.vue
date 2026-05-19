<template>
  <div class="container">
    <h1>🚀 遥感目标智能检测平台</h1>
    <p>基于 YOLO11 的遥感图像目标检测系统</p>

    <el-upload
      class="upload-area"
      drag
      :auto-upload="false"
      :on-change="handleFileChange"
      :before-upload="beforeUpload"
      action="#"
    >
      <el-icon class="el-icon--upload"><UploadFilled /></el-icon>
      <div class="el-upload__text">拖拽图片到这里 或 <em>点击上传</em></div>
      <template #tip>
        <div class="el-upload__tip">支持 jpg/png 格式，大小不超过 5MB</div>
      </template>
    </el-upload>

    <el-button
      type="primary"
      size="large"
      style="margin-top: 20px"
      @click="handleInference"
      :disabled="!selectedFile || loading"
      :loading="loading"
    >
      {{ loading ? "检测中..." : "开始检测" }}
    </el-button>

    <div v-if="resultImageUrl" class="result-container">
      <h3>检测结果：</h3>
      <img :src="resultImageUrl" alt="检测结果" class="result-img" />
      <div class="detections-list">
        <el-tag
          v-for="(item, index) in detections"
          :key="index"
          type="success"
          size="large"
          style="margin: 5px"
        >
          {{ item.class }}: {{ (item.confidence * 100).toFixed(1) }}%
        </el-tag>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from "vue";
import axios from "axios";
import { ElMessage } from "element-plus";
import { UploadFilled } from "@element-plus/icons-vue";

const selectedFile = ref(null);
const loading = ref(false);
const resultImageUrl = ref("");
const detections = ref([]);

const handleFileChange = (file) => {
  selectedFile.value = file.raw;
  resultImageUrl.value = "";
  detections.value = [];
};

const beforeUpload = (file) => {
  const isImage = ["image/jpeg", "image/png"].includes(file.type);
  const isLt5M = file.size / 1024 / 1024 < 5;
  if (!isImage) {
    ElMessage.error("请上传 jpg/png 格式图片");
    return false;
  }
  if (!isLt5M) {
    ElMessage.error("图片大小不能超过 5MB");
    return false;
  }
  return true;
};

const handleInference = async () => {
  if (!selectedFile.value) return;

  loading.value = true;
  const formData = new FormData();
  formData.append("file", selectedFile.value);

  try {
    const res = await axios.post(
      "http://localhost:8000/api/inference/single",
      formData,
    );
    if (res.data.code === 200) {
      ElMessage.success("推理成功！");
      resultImageUrl.value = res.data.data.image_url;
      detections.value = res.data.data.detections;
    } else {
      ElMessage.error(res.data.message || "推理失败");
    }
  } catch (err) {
    ElMessage.error("请求失败，请检查后端服务");
  } finally {
    loading.value = false;
  }
};
</script>

<style scoped>
.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
  text-align: center;
}
.upload-area {
  margin: 30px 0;
}
.result-container {
  margin-top: 40px;
  padding: 20px;
  background: #fafafa;
  border-radius: 8px;
}
.result-img {
  max-width: 100%;
  max-height: 500px;
  border-radius: 8px;
}
.detections-list {
  margin-top: 20px;
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 10px;
}
h1 {
  color: #2c3e50;
}
</style>
